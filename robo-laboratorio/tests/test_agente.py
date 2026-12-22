"""Integração local com respostas HTTP controladas, sem acesso à rede."""
import io
import json
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import httpx
from langchain_openai import ChatOpenAI

import main
from agente import INSTRUCOES
from ferramentas import criar_ferramentas
from laboratorio import Laboratorio


class TestFerramentas(unittest.TestCase):
    def test_mesmo_laboratorio(self):
        lab = Laboratorio()
        ferramentas = criar_ferramentas(lab)
        if not hasattr(ferramentas[1], "invoke"):
            self.skipTest("Aguardando a implementação de consultar_item")
        fs = {f.name: f for f in ferramentas}
        self.assertEqual(len(fs), 5)
        sensor = {"item": "sensor"}
        local = fs["consultar_item"].invoke(sensor)["dados"]["local"]
        fs["mover_para"].invoke({"local": local})
        fs["recolher"].invoke(sensor)
        self.assertEqual(fs["consultar_estado"].invoke({})["dados"]["ocupada"], 2)
        fs["mover_para"].invoke({"local": "bancada"})
        fs["depositar"].invoke(sensor)
        self.assertEqual(lab.entregues, {"sensor"})


@unittest.skipUnless(INSTRUCOES.strip(), "Aguardando o exercício do agente")
class TestAgente(unittest.TestCase):
    def rodar(self, rodadas, limite=48):
        pedidos = []

        def responder(request):
            pedidos.append(json.loads(request.content))
            lote = rodadas[len(pedidos) - 1]
            mensagem = {"role": "assistant", "content": "Entreguei tudo."}
            if lote:
                mensagem["content"] = None
                mensagem["tool_calls"] = [
                    {"id": f"t{len(pedidos)}_{i}", "type": "function",
                     "function": {"name": nome, "arguments": json.dumps(args)}}
                    for i, (nome, args) in enumerate(lote)
                ]
            escolha = {"index": 0, "message": mensagem,
                       "finish_reason": "tool_calls" if lote else "stop"}
            return httpx.Response(200, json={
                "id": "teste", "created": 1, "model": "gpt-4.1-mini",
                "object": "chat.completion", "choices": [escolha],
            })

        saida = io.StringIO()
        lab = Laboratorio()
        with (
            httpx.Client(transport=httpx.MockTransport(responder)) as cliente,
            patch.dict(os.environ, {"OPENAI_API_KEY": "teste"}, clear=True),
            patch("main.load_dotenv"),
            patch("main.LIMITE", limite),
            patch("main.Laboratorio", return_value=lab),
            patch("agente.ChatOpenAI", lambda **kw: ChatOpenAI(http_client=cliente, **kw)),
            patch("builtins.input", return_value=""),
            redirect_stdout(saida),
        ):
            codigo = main.main()
        self.assertEqual(len(pedidos), len(rodadas), saida.getvalue())
        for pedido in pedidos:
            self.assertIs(pedido["parallel_tool_calls"], False)
        return codigo, saida.getvalue(), lab, pedidos

    def test_recusa_e_relato_falso(self):
        codigo, texto, lab, pedidos = self.rodar([[("recolher", {"item": "sensor"})], []])
        self.assertEqual(codigo, 3, texto)
        self.assertIn("outro local", pedidos[-1]["messages"][-1]["content"])
        self.assertIn("Recusas do laboratório: 1", texto)
        self.assertIn("Coletas: 0", texto)
        self.assertIn("Entreguei tudo.", texto)
        self.assertIn("missão incompleta", texto)
        self.assertFalse(lab.concluida())

    def test_lote_bloqueado_e_retomada(self):
        ir = ("mover_para", {"local": "almoxarifado"})
        pegar = ("recolher", {"item": "sensor"})
        codigo, texto, lab, pedidos = self.rodar([[ir, pegar], [("consultar_estado", {})], []])
        self.assertEqual(codigo, 3, texto)
        self.assertEqual(lab.posicao, "base")
        self.assertEqual(lab.inventario, [])
        self.assertIn("Bloqueios: 2", texto)
        self.assertIn("Consultas bem-sucedidas: 1", texto)
        self.assertIn("Total de chamadas solicitadas: 3", texto)
        for msg in pedidos[1]["messages"][-2:]:
            self.assertIn("Lote recusado", msg["content"])

    def test_limite(self):
        codigo, texto, lab, _ = self.rodar([[("recolher", {"item": "suporte"})]], limite=1)
        self.assertEqual(codigo, 2, texto)
        self.assertEqual(lab.inventario, [])
        self.assertIn("Interrupção por limite", texto)

    def test_sensor_primeiro(self):
        roteiro = [
            ("mover_para", {"local": "almoxarifado"}),
            ("recolher", {"item": "sensor"}),
            ("mover_para", {"local": "bancada"}),
            ("depositar", {"item": "sensor"}),
            ("mover_para", {"local": "base"}),
            ("recolher", {"item": "suporte"}),
            ("mover_para", {"local": "camara_fria"}),
            ("recolher", {"item": "amostra"}),
            ("mover_para", {"local": "bancada"}),
            ("depositar", {"item": "amostra"}),
        ]
        codigo, texto, lab, _ = self.rodar([[acao] for acao in roteiro] + [[]])
        self.assertEqual(codigo, 0, texto)
        self.assertTrue(lab.concluida())
        self.assertIn("Movimentos: 5 | Coletas: 3 | Depósitos: 2", texto)
        self.assertIn("Total de chamadas solicitadas: 10", texto)
