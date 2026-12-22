from copy import deepcopy
import unittest

from laboratorio import Laboratorio


class TestLaboratorio(unittest.TestCase):
    def setUp(self):
        self.lab = Laboratorio()

    def recusa(self, acao, argumento, motivo):
        antes = deepcopy(vars(self.lab))
        resposta = acao(argumento)
        self.assertFalse(resposta["sucesso"])
        self.assertIn(motivo, resposta["mensagem"])
        self.assertEqual(antes, vars(self.lab))

    def carregar_amostra(self):
        l = self.lab
        self.assertTrue(l.recolher("suporte")["sucesso"])
        l.mover_para("camara_fria")
        self.assertTrue(l.recolher("amostra")["sucesso"])

    def test_movimento(self):
        self.assertTrue(self.lab.mover_para("bancada")["sucesso"])
        self.assertEqual(self.lab.posicao, "bancada")
        self.recusa(self.lab.mover_para, "rua", "Destino")

    def test_indisponivel(self):
        self.recusa(self.lab.recolher, "sensor", "outro local")
        self.recusa(self.lab.recolher, "caixa", "desconhecido")
        self.recusa(self.lab.depositar, "sensor", "ausente")

    def test_capacidade_exata(self):
        l = self.lab
        l.mover_para("almoxarifado")
        self.assertTrue(l.recolher("sensor")["sucesso"])
        self.assertEqual(l.ocupada, 2)
        self.assertFalse(l.cabe("suporte"))

    def test_capacidade_excedida(self):
        l = self.lab
        l.recolher("suporte")
        l.mover_para("almoxarifado")
        self.recusa(l.recolher, "sensor", "Capacidade")

    def test_sem_suporte(self):
        self.lab.mover_para("camara_fria")
        self.recusa(self.lab.recolher, "amostra", "suporte")

    def test_transporte(self):
        self.carregar_amostra()
        self.recusa(self.lab.depositar, "suporte", "contém")
        self.recusa(self.lab.depositar, "amostra", "bancada")

    def test_entrega_amostra(self):
        self.carregar_amostra()
        l = self.lab
        l.mover_para("bancada")
        l.depositar("amostra")
        self.assertEqual(l.inventario, ["suporte"])
        self.assertEqual(l.entregues, {"amostra"})
        self.assertFalse(l.concluida())
        self.recusa(l.recolher, "amostra", "entregue")

    def test_deposito_temporario(self):
        l = self.lab
        l.mover_para("almoxarifado")
        l.recolher("sensor")
        l.mover_para("base")
        l.depositar("sensor")
        self.assertFalse(l.entregues)
        self.assertEqual(l.consultar_item("sensor")["dados"]["local"], "base")
        self.assertTrue(l.recolher("sensor")["sucesso"])

    def test_missao(self):
        l = self.lab
        self.carregar_amostra()
        l.mover_para("bancada")
        l.depositar("amostra")
        l.depositar("suporte")
        l.mover_para("almoxarifado")
        l.recolher("sensor")
        l.mover_para("bancada")
        l.depositar("sensor")
        self.assertTrue(l.concluida())
        self.recusa(l.recolher, "sensor", "entregue")

    def test_independencia(self):
        outro = Laboratorio()
        self.carregar_amostra()
        self.lab.mover_para("bancada")
        self.lab.depositar("amostra")
        self.assertEqual(outro.posicao, "base")
        self.assertEqual(outro.inventario, [])
        self.assertEqual(outro.locais["amostra"], "camara_fria")
        self.assertFalse(outro.entregues)
