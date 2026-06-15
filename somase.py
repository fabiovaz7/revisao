# funcionarios = [
#     {"Setor": "Jurídico", "Nome": "Anderson", "Salário":1450.00, "Cargo": "Gerente", "Bônus": }
# ]

def cadastrar_funcionario():
    print("=" * 50)
    print("Cadastro de Funcionários")
    print("=" * 50)

    nome = input("Nome do funcionário: ")
    setor = input("Setor do funcionário: ")
    cargo = input("Cargo do funcionário: ")
    salario = float(input("Salário do funcionário: "))
    bonus = float(input("Bônus do funcionário: "))

    linha = f"{nome},{setor},{cargo},{salario:.2f},{bonus:.2f}\n"

    with open("funcionarios.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)

    print("Funcionário cadastrado com sucesso!")
    print("Dados salvos em 'funcionarios.txt'")
    return{"Setor": setor, "Nome": nome, "Salário": salario, "Cargo": cargo, "Bônus": bonus}

novo_funcionario = cadastrar_funcionario()
print("\nDados cadastrados:", novo_funcionario)

def somase(intervalo_lista, criterio, valor_soma):
    
    