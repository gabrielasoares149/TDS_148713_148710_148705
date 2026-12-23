# =====================================================
# gestor.py
# Classe Gestor: classe central do sistema. Guarda a lista
# de países e a lista de metas e implementa as opções do menu.
# =====================================================

import difflib

import indicadores as ind
import utilitarios as ut
from gestorDados import GestorDados
from meta import Meta
from pais import Pais


class Gestor:

    def __init__(self):
        # lista onde ficam armazenados os países (objetos Pais)
        self.lista_paises = []

        # lista onde ficam armazenadas as metas (objetos Meta), pela ordem de criação
        self.lista_metas = []

    def adicionar_pais(self, pais):
        # Adiciona um país à lista de países
        self.lista_paises.append(pais)

    # =====================================================
    # Métodos auxiliares (uso interno)
    # =====================================================
    def _tem_dados(self):
        """Verifica se os datasets já foram carregados."""
        if len(self.lista_paises) == 0:
            print("Ainda não há dados! Carregue primeiro os datasets (opção 1).")
            return False
        return True

    def _formatar(self, valor):
        """Devolve o valor com 2 casas decimais ou 'sem dados'."""
        if valor is None:
            return "sem dados"
        return f"{valor:.2f}"

    def _procurar_pais(self, texto):
        """Procura um país pelo nome ou pelo código (sem distinguir maiúsculas)."""
        texto = texto.lower()

        for pais in self.lista_paises:
            if pais.get_nome().lower() == texto or pais.get_codigo().lower() == texto:
                return pais

        return None

    def _sugerir_paises(self, texto):
        """Devolve até 5 nomes de países parecidos com o texto escrito
        (que o contêm ou que se escrevem de forma semelhante)."""
        texto = texto.lower()
        nomes = []      # nomes dos países em minúsculas
        sugestoes = []  # nomes sugeridos (com a escrita original)

        for pais in self.lista_paises:
            nomes.append(pais.get_nome().lower())

            # 1.º: países cujo nome contém o texto escrito
            if texto in pais.get_nome().lower() and len(sugestoes) < 5:
                sugestoes.append(pais.get_nome())

        # 2.º: países com nomes parecidos (ex: 'portugl' -> 'Portugal')
        for parecido in difflib.get_close_matches(texto, nomes, n=5, cutoff=0.6):
            for pais in self.lista_paises:
                if pais.get_nome().lower() == parecido and pais.get_nome() not in sugestoes:
                    sugestoes.append(pais.get_nome())

        return sugestoes[:5]

    def _pedir_pais(self, mensagem):
        """Pede um país até ser válido. Devolve None se o utilizador carregar só em Enter."""
        while True:
            texto = ut.ler_texto(mensagem, permitir_vazio=True)

            if texto == "":
                return None

            pais = self._procurar_pais(texto)

            if pais is not None:
                return pais

            print("Erro! País não encontrado.")

            sugestoes = self._sugerir_paises(texto)
            if len(sugestoes) > 0:
                print("Talvez queira dizer: " + ", ".join(sugestoes))

    def _procurar_meta_por_nome(self, nome):
        """Procura uma meta pelo nome (sem distinguir maiúsculas)."""
        for meta in self.lista_metas:
            if meta.get_nome().lower() == nome.lower():
                return meta
        return None

    def _mostrar_metas(self):
        """Mostra todas as metas numeradas, pela ordem de criação."""
        for i, meta in enumerate(self.lista_metas, start=1):
            print(f"{i}. {meta}")

    def _escolher_meta(self, mensagem):
        """Mostra as metas e pede ao utilizador que escolha uma (pelo número ou pelo nome).
        Devolve a Meta ou None se não existirem metas / o utilizador cancelar."""
        if len(self.lista_metas) == 0:
            print("Não existem metas registadas.")
            return None

        print("Metas disponíveis:")
        self._mostrar_metas()
        print()

        while True:
            texto = ut.ler_texto(mensagem + " (número ou nome, Enter para cancelar): ",
                                 permitir_vazio=True)

            if texto == "":
                return None

            # Primeiro tenta como número da lista
            if texto.isdigit():
                posicao = int(texto)
                if 1 <= posicao <= len(self.lista_metas):
                    return self.lista_metas[posicao - 1]

            # Se não for um número válido, tenta como nome
            meta = self._procurar_meta_por_nome(texto)
            if meta is not None:
                return meta

            print("Erro! Meta não encontrada.")

    def _escolher_indicador(self, mensagem, permitir_vazio=False):
        """Mostra o menu dos indicadores e devolve a chave escolhida (ou None)."""
        print("Indicadores:")
        for i, chave in enumerate(ind.CHAVES_INDICADORES, start=1):
            print(f"{i}. {ind.nome_indicador(chave)}")

        opcao = ut.ler_inteiro(mensagem, 1, len(ind.CHAVES_INDICADORES), permitir_vazio)

        if opcao is None:
            return None
        return ind.CHAVES_INDICADORES[opcao - 1]

    def _escolher_relacao(self, mensagem, permitir_vazio=False):
        """Mostra o menu das relações e devolve o símbolo escolhido (ou None)."""
        print("Relações:")
        for i, (simbolo, nome) in enumerate(ind.RELACOES, start=1):
            print(f"{i}. {nome} ({simbolo})")

        opcao = ut.ler_inteiro(mensagem, 1, len(ind.RELACOES), permitir_vazio)

        if opcao is None:
            return None
        return ind.RELACOES[opcao - 1][0]

    # =====================================================
    # Opção 1 - Carregar datasets
    # =====================================================
    def carregar_datasets(self):
        ut.titulo("Carregar datasets")

        dados = GestorDados()
        paises = {}   # dicionário temporário {código: Pais}

        try:
            lidos_vida = dados.carregar_esperanca_vida(paises)
            lidos_despesa = dados.carregar_despesa_saude(paises)
            lidos_medicos = dados.carregar_medicos(paises)

        except FileNotFoundError as erro:
            print(f"Erro! Ficheiro não encontrado: {erro.filename}")
            print("Confirme que os 3 ficheiros CSV estão na pasta 'data'.")
            return

        except (OSError, UnicodeDecodeError):
            print("Erro! Não foi possível ler um dos ficheiros CSV.")
            return

        # Só chegamos aqui se tudo correu bem: guarda os países ordenados por nome
        self.lista_paises = []
        for pais in sorted(paises.values(), key=Pais.get_nome):
            self.adicionar_pais(pais)

        print("Datasets carregados com sucesso!")
        print()
        print(f"{'Esperança de vida':20} {lidos_vida:>8} registos lidos")
        print(f"{'Despesa':20} {lidos_despesa:>8} registos lidos")
        print(f"{'Médicos':20} {lidos_medicos:>8} registos lidos")
        print(f"Total de países carregados: {len(self.lista_paises)}")

        if dados.get_linhas_ignoradas() > 0:
            print(f"Linhas ignoradas (regiões, valores em falta ou inválidos): "
                  f"{dados.get_linhas_ignoradas()}")

    # =====================================================
    # Opção 2 - Listar países
    # =====================================================
    def listar_paises(self):
        ut.titulo("Lista de países")

        if not self._tem_dados():
            return

        # A lista já está ordenada e sem duplicados (um objeto Pais por código).
        # Mostra 2 países por linha.
        for i, pais in enumerate(self.lista_paises, start=1):
            print(f"{i:>3}. {pais.get_nome():<35}", end="")

            if i % 2 == 0:
                print()

        # Se o total for ímpar, a última linha ainda não foi terminada
        if len(self.lista_paises) % 2 != 0:
            print()

        print()
        print(f"Total: {len(self.lista_paises)} países")

    # =====================================================
    # Opção 3 - Consultar indicadores de um país / ano
    # =====================================================
    def consultar_indicadores(self):
        ut.titulo("Consultar indicadores de um país / ano")

        if not self._tem_dados():
            return

        pais = self._pedir_pais("País (nome ou código, Enter para cancelar): ")
        if pais is None:
            return

        ano = ut.ler_inteiro("Ano: ", minimo=1)

        print()
        print(f"{pais} - {ano}")
        print()
        print(f"{'Indicador':20} {'Valor':>12}  Unidade")
        print("-" * 55)

        # Mostra os 3 indicadores do país nesse ano
        for chave in ind.CHAVES_INDICADORES:
            valor = pais.get_valor(chave, ano)

            if valor is None:
                unidade = ""
            else:
                unidade = ind.unidade_indicador(chave)

            print(f"{ind.nome_indicador(chave):20} {self._formatar(valor):>12}  {unidade}")

        # Indica os anos em que existem dados, para ajudar o utilizador
        print()
        for chave in ind.CHAVES_INDICADORES:
            anos = pais.get_anos(chave)

            if len(anos) == 0:
                intervalo = "sem dados"
            else:
                intervalo = f"{anos[0]}-{anos[-1]}"

            print(f"Anos com dados de {ind.nome_indicador(chave)}: {intervalo}")

    # =====================================================
    # Opção 4 - Comparar indicadores entre países
    # =====================================================
    def comparar_paises(self):
        ut.titulo("Comparar indicadores entre países")

        if not self._tem_dados():
            return

        pais1 = self._pedir_pais("1.º país (nome ou código, Enter para cancelar): ")
        if pais1 is None:
            return

        # O 2.º país tem de ser diferente do 1.º
        while True:
            pais2 = self._pedir_pais("2.º país (nome ou código, Enter para cancelar): ")

            if pais2 is None:
                return

            if pais2 is pais1:
                print("Erro! Escolha um país diferente do primeiro.")
            else:
                break

        ano = ut.ler_inteiro("Ano: ", minimo=1)

        # Largura das colunas dos países (para o nome caber)
        largura = max(12, len(pais1.get_nome()), len(pais2.get_nome()))

        print()
        print(f"Comparação em {ano}")
        print()
        print(f"{'Indicador':20} {pais1.get_nome():>{largura}} {pais2.get_nome():>{largura}}  Unidade")
        print("-" * (20 + 2 * (largura + 1) + 22))

        for chave in ind.CHAVES_INDICADORES:
            valor1 = self._formatar(pais1.get_valor(chave, ano))
            valor2 = self._formatar(pais2.get_valor(chave, ano))

            print(f"{ind.nome_indicador(chave):20} {valor1:>{largura}} {valor2:>{largura}}  "
                  f"{ind.unidade_indicador(chave)}")

    # =====================================================
    # Opção 5 - Criar meta de saúde
    # =====================================================
    def criar_meta(self):
        ut.titulo("Criar meta de saúde")

        # Nome da meta (não pode estar vazio nem repetido)
        while True:
            nome = ut.ler_texto("Nome da meta (Enter para cancelar): ", permitir_vazio=True)

            if nome == "":
                return

            if self._procurar_meta_por_nome(nome) is not None:
                print("Erro! Já existe uma meta com esse nome.")
            else:
                break

        indicador = self._escolher_indicador("Escolha o indicador: ")
        relacao = self._escolher_relacao("Escolha a relação: ")
        valor = ut.ler_decimal("Valor objetivo: ")

        # Cria a meta e adiciona-a à lista de metas
        meta = Meta(nome, indicador, relacao, valor)
        self.lista_metas.append(meta)

        print()
        print("Meta criada com sucesso!")
        print(meta)

    # =====================================================
    # Opção 6 - Listar metas
    # =====================================================
    def listar_metas(self):
        ut.titulo("Listar metas")

        if len(self.lista_metas) == 0:
            print("Não existem metas registadas.")
            return

        print("Nome | Indicador | Relação | Valor objetivo")
        print()
        self._mostrar_metas()

    # =====================================================
    # Opção 7 - Editar meta
    # =====================================================
    def editar_meta(self):
        ut.titulo("Editar meta")

        meta = self._escolher_meta("Escolha a meta que deseja editar")
        if meta is None:
            return

        print()
        print(f"Meta selecionada: {meta}")
        print("Carregue só em Enter para manter o valor atual.")
        print()

        # Novo nome (não pode coincidir com o de outra meta)
        while True:
            novo_nome = ut.ler_texto(f"Novo nome [{meta.get_nome()}]: ", permitir_vazio=True)

            if novo_nome == "":
                break

            outra = self._procurar_meta_por_nome(novo_nome)

            if outra is not None and outra is not meta:
                print("Erro! Já existe uma meta com esse nome.")
            else:
                meta.set_nome(novo_nome)
                break

        # Novo indicador
        novo_indicador = self._escolher_indicador("Novo indicador (Enter para manter): ",
                                                  permitir_vazio=True)
        if novo_indicador is not None:
            meta.set_indicador(novo_indicador)

        # Nova relação
        nova_relacao = self._escolher_relacao("Nova relação (Enter para manter): ",
                                              permitir_vazio=True)
        if nova_relacao is not None:
            meta.set_relacao(nova_relacao)

        # Novo valor
        novo_valor = ut.ler_decimal(f"Novo valor objetivo [{meta.get_valor()}]: ",
                                    permitir_vazio=True)
        if novo_valor is not None:
            meta.set_valor(novo_valor)

        print()
        print("Meta editada com sucesso!")
        print(meta)

    # =====================================================
    # Opção 8 - Apagar meta
    # =====================================================
    def apagar_meta(self):
        ut.titulo("Apagar meta")

        meta = self._escolher_meta("Escolha a meta que deseja apagar")
        if meta is None:
            return

        self.lista_metas.remove(meta)

        print()
        print(f"A meta '{meta.get_nome()}' foi apagada com sucesso!")
        print()

        # Mostra a lista de metas que ficaram
        if len(self.lista_metas) == 0:
            print("Já não existem metas registadas.")
        else:
            print("Metas restantes:")
            self._mostrar_metas()

    # =====================================================
    # Opção 9 - Visualizar países que cumprem uma meta
    # =====================================================
    def visualizar_paises_cumprem_meta(self):
        ut.titulo("Visualizar países que cumprem uma meta")

        if not self._tem_dados():
            return

        meta = self._escolher_meta("Escolha a meta")
        if meta is None:
            return

        print()
        print(f"Meta selecionada: {meta}")
        print()
        print("1. Listar os países que cumprem a meta num ano")
        print("2. Listar os anos em que um país cumpre a meta")

        modo = ut.ler_inteiro("Escolha uma opção (Enter para cancelar): ", 1, 2,
                              permitir_vazio=True)

        if modo == 1:
            self._paises_que_cumprem_no_ano(meta)
        elif modo == 2:
            self._anos_em_que_pais_cumpre(meta)

    def _paises_que_cumprem_no_ano(self, meta):
        """Lista os países que cumprem a meta num determinado ano."""
        ano = ut.ler_inteiro("Ano: ", minimo=1)
        indicador = meta.get_indicador()
        unidade = ind.unidade_indicador(indicador)

        cumprem = []        # lista de (nome, valor) dos países que cumprem
        com_dados = 0       # países que têm dados nesse ano

        # Percorre todos os países e aplica a relação entre o valor e o objetivo
        for pais in self.lista_paises:
            valor = pais.get_valor(indicador, ano)

            if valor is not None:
                com_dados += 1

                if meta.cumpre(valor):
                    cumprem.append((pais.get_nome(), valor))

        print()
        print(f"Países que cumprem a meta '{meta.get_nome()}' em {ano}:")
        print()

        if len(cumprem) == 0:
            print("Nenhum país cumpre esta meta.")
        else:
            for nome, valor in cumprem:
                print(f"{nome:<40} {valor:>10.2f} {unidade}")

        print()
        print(f"{len(cumprem)} de {com_dados} países com dados em {ano}.")

    def _anos_em_que_pais_cumpre(self, meta):
        """Lista os anos em que um país cumpre a meta."""
        pais = self._pedir_pais("País (nome ou código, Enter para cancelar): ")
        if pais is None:
            return

        indicador = meta.get_indicador()
        unidade = ind.unidade_indicador(indicador)

        cumprem = []        # lista de (ano, valor) dos anos em que cumpre

        # Percorre todos os anos com dados do país
        for ano in pais.get_anos(indicador):
            valor = pais.get_valor(indicador, ano)

            if meta.cumpre(valor):
                cumprem.append((ano, valor))

        print()
        print(f"Anos em que {pais} cumpre a meta '{meta.get_nome()}':")
        print()

        if len(cumprem) == 0:
            print("Este país não cumpre a meta em nenhum ano.")
        else:
            for ano, valor in cumprem:
                print(f"{ano}   {valor:>10.2f} {unidade}")

        print()
        print(f"{len(cumprem)} de {len(pais.get_anos(indicador))} anos com dados.")
