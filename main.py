from limpa_tela import limpar
from case1 import add_tarefa
from case2 import ver_tarefa
from case3 import tirar_tarefa
from case4 import sair
tarefas = ["Jogar bola","Escovar os dentes","Arrumar cama"]

def menu():
    while True:
        try:
            print("""
            1. Adicionar Tarefa
            2. Visualizar Tarefas
            3. Remover Tarefa
            4. Sair
            """)
            escolha = int(input("Escolha uma opção: "))
            
            match escolha:
                case 1:
                    add_tarefa(tarefas)
                case 2:
                    ver_tarefa(tarefas)
                case 3:
                    tirar_tarefa(tarefas)
                case 4:
                    sair()
                    break
                case _:
                    input("\nSelecione alguma das opções apresentadas")
                    limpar()
        except ValueError:
            input("\nOpção inválida")
            limpar()

if __name__ == "__main__":
    menu()