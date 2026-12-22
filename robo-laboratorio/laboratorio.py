"""Simulador independente da rede e do modelo."""

LOCAIS = ("base", "almoxarifado", "camara_fria", "bancada")
PESOS = {"sensor": 2, "amostra": 1, "suporte": 1}
REGRAS = {
    "sensor": "Sensor óptico. Pode ser depositado em qualquer local.",
    "amostra": "Amostra refrigerada. Exige suporte a bordo até a entrega na bancada.",
    "suporte": "Suporte de transporte. Só pode ser depositado vazio, em qualquer local.",
}


def resultado(sucesso, mensagem, **dados):
    return {"sucesso": sucesso, "mensagem": mensagem, "dados": dados}


class Laboratorio:
    capacidade = 2

    def __init__(self):
        self.posicao = "base"
        self.locais = {"sensor": "almoxarifado", "amostra": "camara_fria", "suporte": "base"}
        self.entregues = set()

    # Derivar a carga das localizações evita duas versões do mesmo estado.
    @property
    def inventario(self):
        return [item for item, local in self.locais.items() if local == "robo"]

    @property
    def ocupada(self):
        return sum(PESOS[item] for item in self.inventario)

    def cabe(self, item):
        # TODO 1: verifique se a nova carga respeita o limite.
        return True  # Provisório, aceita até cargas acima do limite.

    def concluida(self):
        return {"sensor", "amostra"} <= self.entregues

    def consultar_estado(self):
        return resultado(True, "Estado atual.", posicao=self.posicao,
                         inventario=self.inventario, ocupada=self.ocupada,
                         capacidade=self.capacidade, entregues=sorted(self.entregues))

    def consultar_item(self, item):
        if item not in self.locais:
            return resultado(False, "Item desconhecido.", opcoes=list(PESOS))
        return resultado(True, "Ficha do item.", item=item, local=self.locais[item],
                         peso=PESOS[item], entregue=item in self.entregues,
                         transporte=REGRAS[item])

    def mover_para(self, local):
        if local not in LOCAIS:
            return resultado(False, "Destino inexistente.", opcoes=list(LOCAIS))
        self.posicao = local
        return resultado(True, f"Robô em {local}.", posicao=local)

    def recolher(self, item):
        if item not in self.locais:
            return resultado(False, "Item desconhecido.", opcoes=list(PESOS))
        if item in self.entregues:
            return resultado(False, "Item já entregue.")
        if item in self.inventario:
            return resultado(False, "Item já está a bordo.")
        if self.locais[item] != self.posicao:
            return resultado(False, "Item em outro local. Consulte a ficha.")
        if item == "amostra" and "suporte" not in self.inventario:
            return resultado(False, "A amostra exige suporte a bordo.")
        if not self.cabe(item):
            return resultado(False, "Capacidade insuficiente.", livre=self.capacidade - self.ocupada)
        self.locais[item] = "robo"
        return resultado(True, f"Coleta de {item} realizada.", inventario=self.inventario,
                         ocupada=self.ocupada)

    def depositar(self, item):
        if item not in self.inventario:
            return resultado(False, "Item ausente do inventário.")
        if item == "suporte" and "amostra" in self.inventario:
            return resultado(False, "O suporte ainda contém a amostra.")
        if item == "amostra" and self.posicao != "bancada":
            return resultado(False, "Deposite a amostra apenas na bancada.")
        self.locais[item] = self.posicao
        if self.posicao == "bancada" and item in ("sensor", "amostra"):
            self.entregues.add(item)
        return resultado(True, f"Depósito de {item} em {self.posicao}.",
                         inventario=self.inventario, entregues=sorted(self.entregues))
