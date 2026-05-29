from limpa_tela import limpar

def ver_tarefa(lista):
    limpar()
    numero = 1
    for tarefa in lista:
        print(f"{numero}.{tarefa}")
        numero+=1
    input("\nPressione alguma tecla para voltar")
    limpar()