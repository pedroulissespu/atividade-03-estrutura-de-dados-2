# Atividade 3 — Estruturas de Dados II

**Disciplina:** Estruturas de Dados II

**Linguagem:** Python

**Referência:** Goodrich, Tamassia & Goldwasser — *Data Structures and Algorithms in Python*

---

## Execução

```bash
python3 redblacktreemap.py
```

---

## Exercício 1 — RedBlackTreeMap

Implementação da classe `RedBlackTreeMap` — um mapa ordenado usando Árvore Rubro-Negra (Red-Black Tree).

### Propriedades da Árvore Rubro-Negra

| Propriedade | Descrição |
|---|---|
| Root Property | A raiz é sempre preta |
| Red Property | Filhos de um nó vermelho são pretos |
| Depth Property | Todos os nós externos têm a mesma profundidade negra |

### Estrutura do Nó

| Campo | Descrição |
|---|---|
| `key` | Chave do par armazenado |
| `value` | Valor do par armazenado |
| `parent` | Referência ao nó pai |
| `left` | Referência ao filho esquerdo |
| `right` | Referência ao filho direito |
| `color` | Cor do nó (RED = True, BLACK = False) |

### Operações Implementadas

| Método | Descrição | Complexidade |
|---|---|---|
| `set(k, v)` | Insere ou atualiza par (chave, valor) com rebalanceamento | $O(\log n)$ |
| `delete(k)` | Remove item com chave k com rebalanceamento | $O(\log n)$ |
| `get(k)` | Retorna valor associado à chave k | $O(\log n)$ |
| `find_min()` | Retorna par com menor chave | $O(\log n)$ |
| `find_ge(k)` | Retorna par com menor chave ≥ k | $O(\log n)$ |
| `find_range(start, stop)` | Retorna pares com chave em [start, stop) | $O(s + \log n)$ |
| `print_tree()` | Imprime estrutura visual com cores (R/B) | $O(n)$ |

### Balanceamento na Inserção (`_fix_insert`)

| Caso | Condição | Ação |
|---|---|---|
| Caso 1 | Tio é preto | Reestruturação trinodal + recoloração |
| Caso 2 | Tio é vermelho | Recoloração + propagação |

### Balanceamento na Remoção (`_fix_deficit`)

| Caso | Condição | Ação |
|---|---|---|
| Caso 1 | Irmão preto com filho vermelho | Reestruturação + recoloração |
| Caso 2 | Irmão preto com filhos pretos | Recoloração + propagação |
| Caso 3 | Irmão vermelho | Rotação de ajuste + reaplicar caso 1 ou 2 |

### Resultado da Execução

![Exercício 1](imagens/ex1.png)

---

## Exercício 2 — Inserções na Rubro-Negra

Inserções sequenciais: (18, 90, 27, 67, 52, 11, 31, 41, 81, 44, 49, 14, 21, 91, 33, 12, 16, 74, 76, 17, 8, 64).

A árvore é impressa após cada inserção.

### Resultado da Execução

![Exercício 2-1](imagens/ex2_1.png)
![Exercício 2-2](imagens/ex2_2.png)
![Exercício 2-3](imagens/ex2_3.png)
![Exercício 2-4](imagens/ex2_4.png)
![Exercício 2-5](imagens/ex2_5.png)
![Exercício 2-6](imagens/ex2_6.png)

---

## Exercício 3 — Remoções na Rubro-Negra

Remoções sequenciais: (49, 18, 27, 31, 21, 90, 76, 11, 8, 14, 33, 16, 74, 81, 91, 41, 17, 52, 44, 12, 64, 67).

A árvore é impressa após cada remoção.

### Resultado da Execução

![Exercício 3-1](imagens/ex3_1.png)
![Exercício 3-2](imagens/ex3_2.png)
![Exercício 3-3](imagens/ex3_3.png)
![Exercício 3-4](imagens/ex3_4.png)
![Exercício 3-5](imagens/ex3_5.png)
![Exercício 3-6](imagens/ex3_6.png)
