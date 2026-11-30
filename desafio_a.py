lista = [3, 7, 2, 9, 7, 3]

def duplicado(lista):
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[j] == lista[i]:
                return lista[i]
    return -1
            
print(duplicado(lista))
