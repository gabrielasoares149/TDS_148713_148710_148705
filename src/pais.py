# =====================================================
# pais.py
# Classe Pais: representa um país e os seus indicadores
# de saúde ao longo dos anos.
# =====================================================


class Pais:

    def __init__(self, nome, codigo):
        # nome do país (ex: Afghanistan)
        self._nome = nome

        # código do país (ex: AFG)
        self._codigo = codigo

        # Esperança de vida por ano: {ano: valor} (anos)
        self._esperanca_vida = {}

        # Despesa em saúde por ano: {ano: valor} ($ internacionais PPP)
        self._despesa = {}

        # Número de médicos por ano: {ano: valor} (por 1000 habitantes)
        self._medicos = {}

    # ---------- getters e setters ----------
    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_codigo(self):
        return self._codigo

    def set_codigo(self, codigo):
        self._codigo = codigo

    def get_esperanca_vida(self):
        return self._esperanca_vida

    def set_esperanca_vida(self, esperanca_vida):
        self._esperanca_vida = esperanca_vida

    def get_despesa(self):
        return self._despesa

    def set_despesa(self, despesa):
        self._despesa = despesa

    def get_medicos(self):
        return self._medicos

    def set_medicos(self, medicos):
        self._medicos = medicos

    # ---------- métodos auxiliares ----------
    def get_dados(self, indicador):
        """Devolve o dicionário {ano: valor} do indicador pedido
        ('esperanca_vida', 'despesa' ou 'medicos')."""
        if indicador == "esperanca_vida":
            return self._esperanca_vida
        elif indicador == "despesa":
            return self._despesa
        elif indicador == "medicos":
            return self._medicos
        else:
            raise ValueError(f"Indicador inválido: {indicador}")

    def set_valor(self, indicador, ano, valor):
        """Guarda o valor de um indicador num determinado ano."""
        self.get_dados(indicador)[ano] = valor

    def get_valor(self, indicador, ano):
        """Devolve o valor do indicador no ano, ou None se não existir."""
        return self.get_dados(indicador).get(ano)

    def get_anos(self, indicador):
        """Devolve a lista ordenada dos anos com dados para o indicador."""
        return sorted(self.get_dados(indicador).keys())

    def __str__(self):
        return f"{self._nome} ({self._codigo})"
