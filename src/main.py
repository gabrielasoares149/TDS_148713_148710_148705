# =====================================================
# main.py
# Classe Main: controla o fluxo principal da aplicação
# (mostrar o menu, ler a opção e chamar o Gestor).
#
# Para executar:  python3 src/main.py
# =====================================================

import utilitarios as ut
from gestor import Gestor


class Main:

    def __init__(self):
        # O Gestor guarda os países e as metas
        self._gestor = Gestor()

    def mostrar_cabecalho(self):
        print("=" * 60)
        print("Plataforma de Monitorização de Indicadores de Saúde")
        print("=" * 60)

    def mostrar_menu(self):
        # Menu principal da aplicação
        print()
        print("-" * 60)
        print("MENU PRINCIPAL")
        print("-" * 60)
        print(" 1. Carregar datasets")
        print(" 2. Listar países")
        print(" 3. Consultar indicadores de um país / ano")
        print(" 4. Comparar indicadores entre países")
        print(" 5. Criar meta de saúde")
        print(" 6. Listar metas")
        print(" 7. Editar meta")
        print(" 8. Apagar meta")
        print(" 9. Visualizar países que cumprem uma meta selecionada")
        print("10. Sair")
        print("-" * 60)

    def executar(self):
        self.mostrar_cabecalho()

        try:
            # O programa funciona em ciclo até o utilizador escolher "Sair"
            while True:
                self.mostrar_menu()

                # Lê a opção escolhida pelo utilizador
                try:
                    opcao = int(input("Escolha uma opção: "))
                except ValueError:
                    # Impede que o programa pare caso sejam introduzidas letras
                    print("Erro! Introduza apenas um número")
                    continue

                if opcao == 1:
                    self._gestor.carregar_datasets()

                elif opcao == 2:
                    self._gestor.listar_paises()

                elif opcao == 3:
                    self._gestor.consultar_indicadores()

                elif opcao == 4:
                    self._gestor.comparar_paises()

                elif opcao == 5:
                    self._gestor.criar_meta()

                elif opcao == 6:
                    self._gestor.listar_metas()

                elif opcao == 7:
                    self._gestor.editar_meta()

                elif opcao == 8:
                    self._gestor.apagar_meta()

                elif opcao == 9:
                    self._gestor.visualizar_paises_cumprem_meta()

                elif opcao == 10:
                    print("Programa encerrado.")
                    break

                else:
                    print("Opção inválida.")
                    continue

                # Depois de cada opção (1 a 9) o utilizador volta ao menu com o 0
                print()
                ut.esperar_voltar()

        except (EOFError, KeyboardInterrupt):
            # Ctrl+C ou fim da entrada: termina sem mostrar erros
            print()
            print("Programa encerrado.")


if __name__ == "__main__":
    Main().executar()
