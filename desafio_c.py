matriz = [[2, 5, 1], [4, 8, 3], [9, 0, 6]]

def soma_diagonal(matriz):
    if len(matriz) != len(matriz[0]):
        return None
    
    soma = 0
    for i in range(len(matriz)):
        soma += matriz[i][i]
    
    return soma
    
print(soma_diagonal(matriz))
