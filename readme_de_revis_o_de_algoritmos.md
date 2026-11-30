# 📚 Revisão de Algoritmos e Estruturas de Dados em Python

Repositório dedicado à prática e consolidação de lógica de programação, manipulação de listas, busca binária, matrizes e recursividade para a prova de algoritmos.

---

## 📋 Checklist de Progresso

- [x] **Desafio A:** Listas e Busca Dupla (`encontrar_duplicado`)
- [ ] **Desafio B:** Busca Binária Adaptada (`contar_menores`)
- [ ] **Desafio C:** Matrizes 2D (`somar_diagonal_principal`)
- [ ] **Desafio D:** Recursividade (`soma_digitos`)

---

## 🧩 Enunciados dos Desafios

### Desafio A — Listas e Busca Dupla
Crie uma função `encontrar_duplicado(numeros)` que receba uma lista de números inteiros e retorne o **primeiro número que aparece mais de uma vez**. Se todos os números forem únicos, retorne `-1`.

* **Exemplo:**
  * **Entrada:** `[3, 7, 2, 9, 7, 3]`
  * **Saída esperada:** `3` *(ou `7`, caso considere a primeira segunda ocorrência na ordem de leitura)*
* **Conceitos praticados:** Laços aninhados (`for`), controle de índices (`i + 1`) e retorno antecipado.

---

### Desafio B — Busca Binária Adaptada
Crie uma função `contar_menores(lista_ordenada, limite)` que receba uma lista **já ordenada** em ordem crescente e um número `limite`, e retorne **quantos elementos** da lista são estritamente menores que `limite` (`< limite`).

* **Exemplo:**
  * **Entrada:** `lista_ordenada = [10, 20, 30, 40, 50]`, `limite = 35`
  * **Saída esperada:** `3` *(referente aos elementos `10`, `20` e `30`)*
* **Restrição:** Utilizar a lógica de ponteiros (`inicio`, `fim`, `meio`) da busca binária em vez de percorrer a lista linearmente.

---

### Desafio C — Matrizes 2D
Crie uma função `somar_diagonal_principal(matriz)` que receba uma matriz quadrada ($N \times N$) e retorne a **soma dos elementos da diagonal principal** (posições onde o índice da linha é igual ao índice da coluna: `[0][0]`, `[1][1]`, etc.). Caso a matriz não seja quadrada (`len(matriz) != len(matriz[0])`) ou esteja vazia, retorne `None`.

* **Exemplo:**
  * **Entrada:** `[[2, 5, 1], [4, 8, 3], [9, 0, 6]]`
  * **Saída esperada:** `16` *(resultado de $2 + 8 + 6$)*
* **Conceitos praticados:** Validação de dimensões de listas bidimensionais e indexação matricial.

---

### Desafio D — Recursividade
Crie uma função recursiva `soma_digitos(n)` que receba um número inteiro positivo `n` e retorne a soma de todos os seus algarismos, **sem** converter o número para `str`.

* **Exemplo:**
  * **Entrada:** `472`
  * **Saída esperada:** `13` *(resultado de $4 + 7 + 2$)*
* **Dica matemática:** Utilize o operador de resto (`n % 10`) para isolar o último dígito e a divisão inteira (`n // 10`) para reduzir o número na chamada recursiva.

---

## 🚀 Como executar os testes

Certifique-se de ter o **Python 3** instalado e execute o arquivo correspondente no terminal:

```bash
python nome_do_arquivo.py
```