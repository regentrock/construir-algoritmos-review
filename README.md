# Revisão de Algoritmos e Estruturas de Dados em Python

Repositório dedicado à prática e consolidação de lógica de programação, manipulação de listas, busca binária, matrizes e recursividade para a prova de algoritmos.

---

## Enunciados dos Desafios

### Desafio A — Listas e Busca Dupla
Crie uma função `encontrar_duplicado(numeros)` que receba uma lista de números inteiros e retorne o **primeiro número que aparece mais de uma vez**. Se todos os números forem únicos, retorne `-1`.

- **Exemplo:**
  - **Entrada:** `[3, 7, 2, 9, 7, 3]`
  - **Saída esperada:** `3` *(ou `7`, caso considere a primeira segunda ocorrência na ordem de leitura)*
- **Conceitos praticados:** Laços aninhados (`for`), controle de índices (`i + 1`) e retorno antecipado.

---

### Desafio B — Busca Binária Adaptada
Crie uma função `contar_menores(lista_ordenada, limite)` que receba uma lista **já ordenada** em ordem crescente e um número `limite`, e retorne **quantos elementos** da lista são estritamente menores que `limite` (`< limite`).

- **Exemplo:**
  - **Entrada:** `lista_ordenada = [10, 20, 30, 40, 50]`, `limite = 35`
  - **Saída esperada:** `3` *(referente aos elementos `10`, `20` e `30`)*
- **Restrição:** Utilizar a lógica de ponteiros (`inicio`, `fim`, `meio`) da busca binária em vez de percorrer a lista linearmente.

---

### Desafio C — Matrizes 2D
Crie uma função `somar_diagonal_principal(matriz)` que receba uma matriz quadrada ($N \times N$) e retorne a **soma dos elementos da diagonal principal** (posições onde o índice da linha é igual ao índice da coluna: `[0][0]`, `[1][1]`, etc.). Caso a matriz não seja quadrada (`len(matriz) != len(matriz[0])`) ou esteja vazia, retorne `None`.

- **Exemplo:**
  - **Entrada:** `[[2, 5, 1], [4, 8, 3], [9, 0, 6]]`
  - **Saída esperada:** `16` *(resultado de $2 + 8 + 6$)*
- **Conceitos praticados:** Validação de dimensões de listas bidimensionais e indexação matricial.

---

### Desafio D — Recursividade
Crie uma função recursiva `soma_digitos(n)` que receba um número inteiro positivo `n` e retorne a soma de todos os seus algarismos, **sem** converter o número para `str`.

- **Exemplo:**
  - **Entrada:** `472`
  - **Saída esperada:** `13` *(resultado de $4 + 7 + 2$)*
- **Dica matemática:** Utilize o operador de resto (`n % 10`) para isolar o último dígito e a divisão inteira (`n // 10`) para reduzir o número na chamada recursiva.

---

### Desafio E — Listas e Contagem de Pares com Soma Alvo
Crie uma função `contar_pares_soma(numeros, alvo)` que receba uma lista de números inteiros e um valor `alvo`, e retorne **quantos pares distintos de índices** `(i, j)` com `i < j` satisfazem `numeros[i] + numeros[j] == alvo`.

- **Exemplo:**
  - **Entrada:** `numeros = [2, 4, 3, 5, 1]`, `alvo = 6`
  - **Saída esperada:** `2` *(pares `(2, 4)` nos índices 0 e 1, e `(5, 1)` nos índices 3 e 4)*
- **Conceitos praticados:** Laços aninhados (`range(i + 1, len(numeros))`), contador acumulador e condição relacional.

---

### Desafio F — Busca Binária em Intervalo Fechado
Crie uma função `contar_no_intervalo(lista_ordenada, minimo, maximo)` que receba uma lista **já ordenada** em ordem crescente e dois valores `minimo` e `maximo` (`minimo <= maximo`), e retorne **quantos elementos** da lista atendem à condição `minimo <= elemento <= maximo`.

- **Exemplo:**
  - **Entrada:** `lista_ordenada = [5, 12, 18, 25, 30, 42]`, `minimo = 12`, `maximo = 30`
  - **Saída esperada:** `4` *(elementos `12`, `18`, `25` e `30`)*
- **Restrição:** Usar busca binária (`inicio`, `fim`, `meio`) para localizar as fronteiras em vez de varrer toda a lista com `for`.

---

### Desafio G — Matrizes 2D e Soma por Linha
Crie uma função `maiores_por_linha(matriz)` que receba uma matriz não vazia de números inteiros e retorne uma **nova lista** contendo o **maior valor de cada linha**. Caso a matriz esteja vazia, retorne `None`.

- **Exemplo:**
  - **Entrada:** `[[12, 4, 19], [8, 25, 3], [7, 11, 6]]`
  - **Saída esperada:** `[19, 25, 11]`
- **Conceitos praticados:** Iteração sobre linhas e colunas (`matriz[i][j]`), rastreamento de máximo local e construção de lista de saída.

---

### Desafio H — Recursividade em Potência
Crie uma função recursiva `potencia(base, expoente)` que receba uma `base` inteira e um `expoente` inteiro maior ou igual a zero, e retorne o resultado de `base` elevado a `expoente` **sem** usar `**` nem `pow()`.

- **Exemplo:**
  - **Entrada:** `base = 3`, `expoente = 4`
  - **Saída esperada:** `81` *(resultado de $3 \times 3 \times 3 \times 3$)*
- **Dica:** Defina o caso base quando `expoente == 0` (retorna `1`) e reduza `expoente - 1` a cada chamada recursiva.

---

## Checklist de Revisão

| Desafio | Tema | Status |
| :--- | :--- | :---: |
| Desafio A | Listas e Busca Dupla | [x] |
| Desafio B | Busca Binária (Menores que limite) | [x] |
| Desafio C | Matrizes 2D (Diagonal Principal) | [x] |
| Desafio D | Recursividade (Soma de Dígitos) | [x] |
| Desafio E | Listas (Contagem de Pares com Soma Alvo) | [ ] |
| Desafio F | Busca Binária (Contagem em Intervalo) | [ ] |
| Desafio G | Matrizes 2D (Maior Elemento por Linha) | [ ] |
| Desafio H | Recursividade (Potência) | [ ] |
