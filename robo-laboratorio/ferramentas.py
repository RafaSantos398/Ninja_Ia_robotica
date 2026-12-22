from langchain.tools import tool


def criar_ferramentas(lab):
    @tool
    def consultar_estado() -> dict:
        """Confira posição, inventário, carga e entregas antes de decidir ou concluir."""
        return lab.consultar_estado()

    # TODO 1: Consulte a ficha do item.
    # Adicione @tool, uma docstring com os itens aceitos e delegue a lab.
    def consultar_item(item: str) -> dict:
        raise NotImplementedError("Complete consultar_item.")

    @tool
    def mover_para(local: str) -> dict:
        """Vá diretamente a base, almoxarifado, camara_fria ou bancada."""
        return lab.mover_para(local)

    # TODO 2: Solicite a coleta do item na posição atual.
    # Adicione @tool, uma docstring com os itens aceitos e delegue a lab.
    def recolher(item: str) -> dict:
        raise NotImplementedError("Complete recolher.")

    @tool
    def depositar(item: str) -> dict:
        """Retire sensor, amostra ou suporte da carga no local atual. Entregas na bancada."""
        return lab.depositar(item)

    return [consultar_estado, consultar_item, mover_para, recolher, depositar]
