tarefas = []

while True:
    print("\n=== LISTA DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a nova tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa ainda.")
        else:
            print("\nSuas tarefas:")
            for i, t in enumerate(tarefas):
                print(f"{i + 1} - {t}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nada para remover.")
        else:
            for i, t in enumerate(tarefas):
                print(f"{i + 1} - {t}")

            try:
                remover = int(input("Digite o número da tarefa: "))
                if 1 <= remover <= len(tarefas):
                    tarefas.pop(remover - 1)
                    print("Tarefa removida!")
                else:
                    print("Número inválido.")
            except:
                print("Digite um número válido.")

    elif opcao == "4":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")