numeros = [2, 4, 3, 5, 1]
alvo = 6

def contar_pares_soma(numeros, alvo):
    total = 0
    for i in range(len(numeros)):
        for j in range(i + 1, len(numeros)):
            if numeros[i] + numeros[j] == alvo:
                total += 1
    return total

print(contar_pares_soma(numeros, alvo))
