# =====================================================
# indicadores.py
# Informação sobre os 3 indicadores de saúde e sobre as
# relações possíveis numa meta. Está aqui num único sítio
# para ser reutilizada por todas as classes.
# =====================================================

# chave do indicador -> (nome para mostrar, unidade)
INDICADORES = {
    "esperanca_vida": ("Esperança de vida", "anos"),
    "despesa": ("Despesa em saúde", "$ PPP por habitante"),
    "medicos": ("Médicos", "por 1000 habitantes"),
}

# Ordem pela qual os indicadores aparecem nos menus (1, 2, 3)
CHAVES_INDICADORES = ["esperanca_vida", "despesa", "medicos"]

# (símbolo, nome) das relações possíveis, pela ordem dos menus (1 a 5)
RELACOES = [
    (">", "maior"),
    ("<", "menor"),
    ("==", "igual"),
    (">=", "maior ou igual"),
    ("<=", "menor ou igual"),
]


def nome_indicador(chave):
    """Devolve o nome do indicador (ex: 'Esperança de vida')."""
    return INDICADORES[chave][0]


def unidade_indicador(chave):
    """Devolve a unidade do indicador (ex: 'anos')."""
    return INDICADORES[chave][1]


def nome_relacao(simbolo):
    """Devolve o nome da relação a partir do símbolo (ex: '>=' -> 'maior ou igual')."""
    for simbolo_lista, nome in RELACOES:
        if simbolo_lista == simbolo:
            return nome
    return simbolo
