import funcoes as fn

fn.ininciar_banco()
fn.inserir_dados()

while True:
    print("\n1 - Ver funcionários | 2 - Ver projetos | 3 - Buscar horas por nome | 0 - Sair")
    opcao = input("Escolha: ")

    match opcao:
        case "1":
            for f in fn.buscar_funcionarios():
                print(f)
        case "2":
            for p in fn.buscar_projetos(): #imprime cada tupla em uma linha
                print(p)
        case "3":
            nome = input("Nome do funcionário: ")
            for linha in fn.buscar_horas_funcionario(nome):
                print(linha)
        case "0":
            print("Encerrando...")
            break  # Sai do while True e encerra o programa
        case _:
            print("Opção inválida, tente novamente.")