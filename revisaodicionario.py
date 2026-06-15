# **Kwargs - argumentos nomeados variaveis
# Captura qualquer argumento como um dicionário 

def exibir_info(**dados): # **Kwargs vira dicionário 
    for chave, valor in dados.items():
        print(f"{chave}: {valor}")

exibir_info(nome="Cristiano Ronaldo", idade=41, cidade="Funchal", time="Al Nassr")

