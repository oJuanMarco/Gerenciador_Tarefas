from limpa_tela import limpar

def tirar_tarefa(lista):
    limpar()
    while True:
        try:
            deletar = int(input("Informe o número da tarefa que deseja excluir: "))
            if deletar > len(lista) or deletar<1:
                input("\nErro: Nenhuma tarefa para remover ")
                limpar()
                return
            else:
                input (f"Tarefa '{lista[deletar-1]}' removida com sucesso! ")
                del lista[deletar-1]
            
                limpar()
                return

        except ValueError:
            input("\nErro: Entrada inválida! Digite um número correspondente à tarefa ")
            limpar()
