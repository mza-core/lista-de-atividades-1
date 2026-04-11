def adicionar_tarefa():
    tarefa = input("Digite a tarefa: ")
    with open("tarefas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(tarefa + "\n")
    print("Tarefa adicionada com sucesso!\n")

def listar_tarefas():
    try:
        with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
            tarefas = arquivo.readlines()
            if not tarefas:
                print("Nenhuma tarefa encontrada.\n")
            else:
                print("\n--- Lista de Tarefas ---")
                for i, tarefa in enumerate(tarefas, start=1):
                    print(f"{i}. {tarefa.strip()}")
                print()
    except FileNotFoundError:
        print("Arquivo de tarefas não encontrado. Adicione uma tarefa primeiro.\n")

def menu():
    while True:
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

# Executa o programa
menu()