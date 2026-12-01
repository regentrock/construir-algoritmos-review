lista_ordenada = [5, 12, 18, 25, 30, 42]
minimo = 12
maximo = 30


def contar_no_intervalo(lista_ordenada, minimo, maximo):
    def contar_menores(limite):
        inicio, fim = 0, len(lista_ordenada) - 1
        while inicio <= fim:
            meio = (inicio + fim) // 2
            if lista_ordenada[meio] < limite:
                inicio = meio + 1
            else:
                fim = meio - 1
        return inicio

    return contar_menores(maximo + 1) - contar_menores(minimo)


print(contar_no_intervalo(lista_ordenada, minimo, maximo))
