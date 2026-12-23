# =====================================================
# utilitarios.py
# Funções auxiliares: mostrar títulos e ler dados do
# utilizador com validação (para o programa nunca "rebentar"
# quando o utilizador escreve algo inválido).
# =====================================================

import math


def titulo(texto):
    """Mostra um título entre duas linhas de separação."""
    print()
    print("-" * 50)
    print(texto)
    print("-" * 50)


def ler_texto(mensagem, permitir_vazio=False):
    """Lê um texto. Se não for permitido vazio, repete até escrever algo."""
    while True:
        texto = input(mensagem).strip()

        if texto != "" or permitir_vazio:
            return texto

        print("Erro! Não pode deixar em branco.")


def ler_inteiro(mensagem, minimo=None, maximo=None, permitir_vazio=False):
    """Lê um número inteiro (dentro dos limites, se existirem).
    Devolve None se o utilizador carregar só em Enter (quando permitido)."""
    while True:
        texto = input(mensagem).strip()

        # Enter sem escrever nada = cancelar / manter o valor atual
        if texto == "" and permitir_vazio:
            return None

        try:
            numero = int(texto)
        except ValueError:
            # Caso o utilizador escreva letras ou símbolos
            print("Erro! Introduza apenas um número inteiro.")
            continue

        if minimo is not None and numero < minimo:
            print(f"Erro! O valor mínimo é {minimo}.")
        elif maximo is not None and numero > maximo:
            print(f"Erro! O valor máximo é {maximo}.")
        else:
            return numero


def ler_decimal(mensagem, permitir_vazio=False):
    """Lê um número decimal (aceita vírgula ou ponto).
    Devolve None se o utilizador carregar só em Enter (quando permitido)."""
    while True:
        texto = input(mensagem).strip()

        if texto == "" and permitir_vazio:
            return None

        try:
            numero = float(texto.replace(",", "."))
        except ValueError:
            print("Erro! Introduza apenas um número.")
            continue

        # float() aceita 'nan' e 'inf', que não fazem sentido numa meta
        if not math.isfinite(numero):
            print("Erro! Introduza um número válido.")
            continue

        return numero


def esperar_voltar():
    """Obriga o utilizador a carregar em 0 para voltar ao menu principal."""
    while True:
        try:
            voltar = int(input("Para voltar atrás carregue no 0: "))

            if voltar == 0:
                break

            # Se introduzir outro número, mostra erro
            print("Erro! Introduza o número 0")

        except ValueError:
            # Caso o utilizador escreva letras ou símbolos
            print("Erro! Introduza o número 0")
