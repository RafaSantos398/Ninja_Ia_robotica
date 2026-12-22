"""Integração local com respostas do Gemini controladas, sem acesso à rede."""
import io
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import httpx
from google.genai import types
from google.genai.errors import ClientError, ServerError

import main
from agente import INSTRUCOES
from ferramentas import criar_ferramentas
from laboratorio import Laboratorio


class TestFerramentas(unittest.TestCase):
    def test_consultar_item(self):
        lab = Laboratorio()
        consulta = criar_ferramentas(lab)[1]
        self.assertTrue(hasattr(consulta, "invoke"), "Adicione @tool em consultar_item")
        for item in ("sensor", "amostra", "suporte", "inexistente"):
            self.assertEqual(consulta.invoke({"item": item}), lab.consultar_item(item))

    def test_mesmo_laboratorio(self):
        lab = Laboratorio()
        ferramentas = criar_ferramentas(lab)
        for ferramenta in ferramentas:
            self.assertTrue(hasattr(ferramenta, "invoke"), f"Confira @tool em {ferramenta}")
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

        def responder(**pedido):
            pedidos.append(pedido)
            lote = rodadas[len(pedidos) - 1]
            if isinstance(lote, Exception):
                raise lote
            partes = [types.Part.from_function_call(name=nome, args=args)
                      for nome, args in lote]
            if not partes:
                partes = [types.Part(text="Entreguei tudo.")]
            mensagem = types.Content(role="model", parts=partes)
            return types.GenerateContentResponse(candidates=[
                types.Candidate(content=mensagem, finish_reason="STOP")
            ])

        saida = io.StringIO()
        lab = Laboratorio()
        with (
            patch("google.genai.models.Models.generate_content", side_effect=responder),
            patch.dict(os.environ, {"GOOGLE_API_KEY": "teste", "SYSTEMROOT": os.getenv("SYSTEMROOT", "")}, clear=True),
            patch("main.load_dotenv"),
            patch("main.LIMITE", limite),
            patch("main.Laboratorio", return_value=lab),
            patch("builtins.input", return_value=""),
            redirect_stdout(saida),
        ):
            codigo = main.main()
        self.assertEqual(len(pedidos), len(rodadas), saida.getvalue())
        for pedido in pedidos:
            self.assertTrue(pedido["model"].endswith("gemini-3.5-flash-lite"))
        return codigo, saida.getvalue(), lab, pedidos

    @patch("middleware.sleep")
    def test_recupera_sem_repetir_coleta(self, pausa):
        codigo, texto, lab, pedidos = self.rodar([
            [("recolher", {"item": "suporte"})],
            ServerError(503, {}), httpx.ReadTimeout("teste"), [],
        ])
        self.assertEqual(codigo, 3, texto)
        self.assertEqual(lab.inventario, ["suporte"])
        self.assertIn("Total de chamadas solicitadas: 1", texto)
        self.assertEqual(pedidos[1]["contents"], pedidos[3]["contents"])
        self.assertEqual([c.args[0] for c in pausa.call_args_list], [3, 6])

    @patch("middleware.sleep")
    def test_limite_temporario(self, pausa):
        erro = ClientError(429, {"error": {"details": [{"retryDelay": "17s"}]}})
        codigo, texto, _, _ = self.rodar([erro, []])
        self.assertEqual(codigo, 3, texto)
        pausa.assert_called_once_with(18)

    @patch("middleware.sleep")
    def test_cota_diaria(self, pausa):
        erro = ClientError(429, {"error": {"message": "RequestsPerDay, retry in 15s"}})
        codigo, texto, _, _ = self.rodar([erro])
        self.assertEqual(codigo, 1)
        self.assertIn("verifique a cota", texto)
        pausa.assert_not_called()

    @patch("middleware.sleep")
    def test_esgota_tentativas(self, pausa):
        codigo, texto, _, _ = self.rodar([ServerError(503, {}) for _ in range(4)])
        self.assertEqual(codigo, 1)
        self.assertIn("Tentativas esgotadas", texto)
        self.assertEqual(pausa.call_count, 3)

    @patch("middleware.sleep")
    def test_nao_repete_erro_de_cliente(self, pausa):
        for status in (400, 403, 429):
            with self.subTest(status=status):
                codigo, _, _, _ = self.rodar([ClientError(status, {})])
                self.assertEqual(codigo, 1)
        pausa.assert_not_called()

    def test_recusa_e_relato_falso(self):
        codigo, texto, lab, pedidos = self.rodar([[("recolher", {"item": "sensor"})], []])
        self.assertEqual(codigo, 3, texto)
        self.assertIn("outro local", str(pedidos[-1]["contents"][-1]))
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
        self.assertEqual(str(pedidos[1]["contents"]).count("Lote recusado"), 2)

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
