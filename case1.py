from limpa_tela import limpar

def add_tarefa(lista):
     
    limpar()
    nova_tarefa = input("Digite a tarefa à adicionar: ")
    lista.append(nova_tarefa)
    input (f"Tarefa '{lista[-1]}' adicionada com sucesso! ")
    limpar()
    return