
# Fase 1 - Variável que receve entrada via input e imprimi o nome na tela 

# nome = input("Digite seu nome: ")
# print("Olá,", nome)

# Fase 2 - Lista e laço while
# Agora guardamos vário nomes (vai cair na prova)
nomes = []

# While cria um laço infinito  - só para quando "break"
while True:
    nome = input("Digite um nome (ou 's' para sair): ")

    if nome == 's':
        break

    nomes.append(nome)

# for n in nomes:
#     print(f"Nomes Listados: ", n)
    
# Fase 3 - Busca de nomes na lista 
busca = input("Pesquisar nome: ")

# 'in' verifica se o valor existe dentro da lista
if busca in nomes: 
    print(f" {busca} encontrado")
else:
    print(f" O nome requerido ({busca}) não está na lista")
    
# 'for' é usado para percorrer toda lista (Banco de Dados)

for i, n in enumerate(nomes, 1):
    print(f"{i}. {n}")

# Fase 4 - Salvar e carregar do arquivo de texto (Não vai cair na prova)
with open("nomes.txt", "w", encoding="utf-8") as arquivo:
    for nome in nomes:
        arquivo.write(nome + "\n")
print("Nomes salvos com sucesso!")

# Exibir os nomes do arquivo nomes.txt
with open("nomes.txt", "r", encoding="utf-8") as arquivo:
    nomes_carregados = arquivo.read().splitlines()

print("Nomes carregados: ", nomes_carregados)

# Fase 5 : Tratamento de erros 
# Validação: nome não pode ser vazio ou só com espaços
try:

    with open("nomes.txt", "r", encoding="utf-8") as f:
        nomes = f.read().splitlines()
except FileNotFoundError:  # Corrigido de FileExistsError para FileNotFoundError
    # Arquivo não exixte ainda - começa a lista vazia
    print("Arquivo não encontrado. Iniciando vazio.")
    nomes = []
 
def validar_nome(nome):
    if not nome.strip():
        raise ValueError("Nome não pode ser vazio!")
    return nome.strip()

try: 
    nome = validar_nome(input("Nome: "))
    nomes.append(nome)
except ValueError as e:
    print(f"Erro: {e}")

 # Fase 6 - Organizaçõa com funções 
 # Cada função faz UMA coisa - princípio básico 
 
 # Cada função tem o nome que descreve o que ela faz

ARQUIVO = "nomes.txt"

def carregar_nomes():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        return []
    
def salvar_nomes(nomes):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        for nome in nomes: 
            f.write(nome + "\n")

def adicionar_nomes(nomes, nome):
    if not nome.strip():
        raise ValueError("Nome vazio.")
    nomes.append(nome.strip())
    
def buscar_nome(nomes, busca):
    return busca in nomes

def listar_nomes(nomes): 
    for i, n in enumerate(nomes, 1):
        print(f"{i}. {n}")

nomes = carregar_nomes()

# Fase 7 - Criação do menu com todas as funções 

def menu():
    print("\n --- Cadasro de nomes --- ")
    print("1. Adicionar nome")
    print("2. Listar nome")
    print("3. Buscar nome")
    print("4. Salvar e sair")
    return input("Opção: ")

if __name__=="__main__":
    nomes = carregar_nomes()

    while True:
        opcao = menu()
        
        if opcao == "1":
            try:
                adicionar_nomes(nomes, input("Nome: "))
                print("Adicionado!")
            except ValueError as e:
                print(f"Error: {e}")
            
        elif opcao == "2":
            print("\n--- Lista de Nomes ---")
            listar_nomes(nomes)

        elif opcao == "3":
            busca = input("Buscar: ")
            achou = buscar_nome(nomes, busca)
            print("Encontrado!" if achou else "Não encontrado")

        elif opcao == "4":
            salvar_nomes(nomes)
            print("Salvo, até logo!")
            break





 