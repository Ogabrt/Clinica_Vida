# Sistema Clínica Vida
pacientes = []

def menu():
    print("\n--- SISTEMA CLÍNICA VIDA ---")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos")
    print("5. Sair")
    return input("Escolha uma opção: ")

while True:
    opcao = menu()
    if opcao == "1":
        nome = input("Nome: ")
        try:
            idade = int(input("Idade: "))
            telefone = input("Telefone: ")
            pacientes.append({"nome": nome, "idade": idade, "telefone": telefone})
            print("Paciente cadastrado!")
        except ValueError:
            print("Erro: Idade deve ser um número inteiro.")
    elif opcao == "2":
        if not pacientes:
            print("Nenhum paciente.")
        else:
            idades = [p["idade"] for p in pacientes]
            print(f"Total: {len(pacientes)} | Média idade: {sum(idades)/len(pacientes):.1f}")
            print(f"Mais novo: {min(pacientes, key=lambda x: x['idade'])['nome']}")
            print(f"Mais velho: {max(pacientes, key=lambda x: x['idade'])['nome']}")
    elif opcao == "3":
        nome = input("Nome: ")
        encontrados = [p for p in pacientes if nome.lower() in p["nome"].lower()]
        for p in encontrados: print(f"{p['nome']}, {p['idade']} anos")
    elif opcao == "4":
        for p in pacientes: print(f"{p['nome']} - {p['idade']} anos - {p['telefone']}")
    elif opcao == "5":
        break
    else:
        print("Opção inválida.")