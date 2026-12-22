from langchain.tools import tool


def criar_ferramentas(lab):
    @tool
    def consultar_estado() -> dict:
        """Confira posição, inventário, carga e entregas antes de decidir ou concluir."""
        return lab.consultar_estado()

    @tool
    def consultar_item(item: str) -> dict:
        """Descubra local, peso, entrega e transporte de sensor, amostra ou suporte."""
        return lab.consultar_item(item)

    @tool
    def mover_para(local: str) -> dict:
        """Vá diretamente a base, almoxarifado, camara_fria ou bancada."""
        return lab.mover_para(local)

    @tool
    def recolher(item: str) -> dict:
        """Recolha sensor, amostra ou suporte na posição atual."""
        return lab.recolher(item)

    @tool
    def depositar(item: str) -> dict:
        """Retire sensor, amostra ou suporte da carga no local atual. Entregas na bancada."""
        return lab.depositar(item)

    return [consultar_estado, consultar_item, mover_para, recolher, depositar]
