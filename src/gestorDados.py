# =====================================================
# gestorDados.py
# Classe GestorDados: responsável por ler os ficheiros CSV
# (Our World in Data) e preencher os objetos Pais.
# =====================================================

import csv
import os

from pais import Pais


class GestorDados:

    # Nomes dos ficheiros na pasta 'data'
    FICHEIRO_ESPERANCA_VIDA = "esperanca_vida.csv"
    FICHEIRO_DESPESA_SAUDE = "despesa_saude.csv"
    FICHEIRO_MEDICOS = "medicos.csv"

    # Posição de cada coluna nos CSV: Entity, Code, Year, Valor
    COL_NOME = 0
    COL_CODIGO = 1
    COL_ANO = 2
    COL_VALOR = 3

    def __init__(self, pasta_dados=None):
        # Se não for indicada, a pasta 'data' fica ao lado da pasta 'src'
        if pasta_dados is None:
            pasta_src = os.path.dirname(os.path.abspath(__file__))
            pasta_dados = os.path.join(pasta_src, "..", "data")

        self._pasta_dados = pasta_dados

        # Número de linhas que foram ignoradas ao ler os ficheiros
        self._linhas_ignoradas = 0

    def get_pasta_dados(self):
        return self._pasta_dados

    def get_linhas_ignoradas(self):
        return self._linhas_ignoradas

    def _ler_csv(self, nome_ficheiro):
        """Lê um ficheiro CSV e devolve uma lista de registos (nome, código, ano, valor).
        Pode levantar FileNotFoundError se o ficheiro não existir."""
        caminho = os.path.join(self._pasta_dados, nome_ficheiro)
        registos = []

        with open(caminho, "r", encoding="utf-8-sig", newline="") as ficheiro:

            # A primeira linha é o cabeçalho: é lida e ignorada
            cabecalho = ficheiro.readline()

            # Descobre o separador (alguns CSV usam ';' em vez de ',')
            if cabecalho.count(";") >= 3:
                separador = ";"
            else:
                separador = ","

            leitor = csv.reader(ficheiro, delimiter=separador)

            for linha in leitor:

                # Linhas em branco não contam
                if len(linha) == 0:
                    continue

                # Linha incompleta
                if len(linha) <= self.COL_VALOR:
                    self._linhas_ignoradas += 1
                    continue

                nome = linha[self.COL_NOME].strip()
                codigo = linha[self.COL_CODIGO].strip()

                # Ignora regiões/agregados (ex: 'Africa', 'World'), que não são países
                # e não têm um código de país (ex: PRT) ou têm um código 'OWID_...'
                if codigo == "" or codigo.startswith("OWID_"):
                    self._linhas_ignoradas += 1
                    continue

                # Converte o ano para inteiro e o valor para float
                try:
                    ano = int(linha[self.COL_ANO])
                    valor = float(linha[self.COL_VALOR].replace(",", "."))
                except ValueError:
                    # Valor em falta ou mal formatado
                    self._linhas_ignoradas += 1
                    continue

                registos.append((nome, codigo, ano, valor))

        return registos

    def _preencher_paises(self, paises, nome_ficheiro, indicador):
        """Lê um ficheiro e guarda os valores no país correspondente.
        'paises' é um dicionário {código: Pais}. Devolve o nº de registos lidos."""
        registos = self._ler_csv(nome_ficheiro)

        for nome, codigo, ano, valor in registos:

            # Se o país ainda não existe, cria-o
            if codigo not in paises:
                paises[codigo] = Pais(nome, codigo)

            paises[codigo].set_valor(indicador, ano, valor)

        return len(registos)

    def carregar_esperanca_vida(self, paises):
        return self._preencher_paises(paises, self.FICHEIRO_ESPERANCA_VIDA, "esperanca_vida")

    def carregar_despesa_saude(self, paises):
        return self._preencher_paises(paises, self.FICHEIRO_DESPESA_SAUDE, "despesa")

    def carregar_medicos(self, paises):
        return self._preencher_paises(paises, self.FICHEIRO_MEDICOS, "medicos")
