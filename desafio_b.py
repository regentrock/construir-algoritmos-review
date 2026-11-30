lista_ordenada = [10, 20, 30, 40, 50]
limite = 35


def contar_menores(lista_ordenada, limite):
    inicio = 0
    fim = len(lista_ordenada) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista_ordenada[meio] < limite:
            inicio = meio + 1
        else:
            fim = meio - 1

    return inicio


print(contar_menores(lista_ordenada, limite))
