# =====================================================
# meta.py
# Classe Meta: representa uma meta de saúde criada pelo
# utilizador (ex: Esperança de vida >= 80).
# =====================================================

import indicadores as ind


class Meta:

    def __init__(self, nome, indicador, relacao, valor):
        # nome/código da meta
        self._nome = nome

        # indicador associado: 'esperanca_vida', 'despesa' ou 'medicos'
        self._indicador = indicador

        # tipo de comparação: >, <, ==, >= ou <=
        self._relacao = relacao

        # valor objetivo
        self._valor = valor

    # ---------- getters e setters ----------
    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_indicador(self):
        return self._indicador

    def set_indicador(self, indicador):
        self._indicador = indicador

    def get_relacao(self):
        return self._relacao

    def set_relacao(self, relacao):
        self._relacao = relacao

    def get_valor(self):
        return self._valor

    def set_valor(self, valor):
        self._valor = valor

    # ---------- métodos ----------
    def cumpre(self, valor):
        """Devolve True se o valor recebido cumpre a meta
        (aplica a relação entre o valor e o valor objetivo)."""
        if self._relacao == ">":
            return valor > self._valor
        elif self._relacao == "<":
            return valor < self._valor
        elif self._relacao == "==":
            # Compara com 2 casas decimais, que é o que o utilizador vê no ecrã
            return round(valor, 2) == round(self._valor, 2)
        elif self._relacao == ">=":
            return valor >= self._valor
        elif self._relacao == "<=":
            return valor <= self._valor
        else:
            return False

    def __str__(self):
        return (f"{self._nome} | {ind.nome_indicador(self._indicador)} | "
                f"{ind.nome_relacao(self._relacao)} ({self._relacao}) | "
                f"{self._valor} {ind.unidade_indicador(self._indicador)}")
