#   Fuções com *args - calculadora flexível

def estatisticas(*numeros): # função
    total = sum(numeros) # guarda a soma 
    media = total / len(numeros) # total / todos
    maximo = max(numeros) # pega o máximo
    minimo = min(numeros) # pega o mínimo
    print(f"Total: {total} | Média: {media:.2f} | Máx: {maximo} | Min: {minimo}")

# Tublas
estatisticas(10, 20, 30)
estatisticas(59, 58, 80, 90 ,46)
estatisticas(70, 89, 49)

# Listas
lista = (80, 90, 95)
estatisticas(*lista)