## Exercițiul 1 

Sunt familiar cu algoritmul pe o scara de 4/5. Pentru redactare am folosit markdown si cv tool pe net de converter md to pdf.

### Pasul 1 · Adăugăm nodul 8

Avem S = {1}. Muchiile eligibile sunt

| Muchie | Cost |
|---|---:|
| 1 — 8 | 5 |
| 1 — 9 | 9 |

Alegem 1 — 8, cu costul 5.

- Noduri incluse după pas — {1, 8}.
- Cost acumulat — 5.

### Pasul 2 · Adăugăm nodul 6

Avem S = {1, 8}. Muchiile eligibile sunt

| Muchie | Cost |
|---|---:|
| 8 — 6 | 7 |
| 8 — 4 | 8 |
| 1 — 9 | 9 |

Alegem 8 — 6, cu costul 7.

- Noduri incluse — {1, 6, 8}.
- Cost acumulat — 5 + 7 = 12.

### Pasul 3 · Adăugăm nodul 2

Avem S = {1, 6, 8}. Muchiile eligibile sunt

| Muchie | Cost |
|---|---:|
| 6 — 2 | 2 |
| 8 — 4 | 8 |
| 1 — 9 | 9 |
| 6 — 3 | 9 |

Alegem 6 — 2, cu costul 2.

- Noduri incluse — {1, 2, 6, 8}.
- Cost acumulat — 12 + 2 = 14.

Muchia de cost 2 devine eligibilă abia după includerea lui 6. Din acest motiv, costurile muchiilor alese de Prim nu trebuie să fie în ordine crescătoare.

### Pasul 4 · Adăugăm nodul 4

Nodul 2 nu aduce alte muchii către exterior. Rămân

| Muchie | Cost |
|---|---:|
| 8 — 4 | 8 |
| 1 — 9 | 9 |
| 6 — 3 | 9 |

Alegem 8 — 4, cu costul 8.

- Noduri incluse — {1, 2, 4, 6, 8}.
- Cost acumulat — 14 + 8 = 22.

### Pasul 5 · Adăugăm nodul 3

După includerea lui 4, avem

| Muchie | Cost |
|---|---:|
| 4 — 3 | 5 |
| 4 — 9 | 7 |
| 1 — 9 | 9 |
| 6 — 3 | 9 |

Alegem 4 — 3, cu costul 5.

- Noduri incluse — {1, 2, 3, 4, 6, 8}.
- Cost acumulat — 22 + 5 = 27.

Muchia 6 — 3 are acum ambele capete incluse și nu mai este eligibilă.

### Pasul 6 · Adăugăm nodul 7

Muchiile eligibile sunt

| Muchie | Cost |
|---|---:|
| 3 — 7 | 4 |
| 3 — 5 | 7 |
| 4 — 9 | 7 |
| 1 — 9 | 9 |

Alegem 3 — 7, cu costul 4.

- Noduri incluse — {1, 2, 3, 4, 6, 7, 8}.
- Cost acumulat — 27 + 4 = 31.

### Pasul 7 · Adăugăm nodul 5

Muchiile eligibile sunt

| Muchie | Cost |
|---|---:|
| 7 — 5 | 5 |
| 3 — 5 | 7 |
| 4 — 9 | 7 |
| 1 — 9 | 9 |

Alegem 7 — 5, cu costul 5. Putem folosi muchia în această direcție deoarece la exercițiul 1 graful este neorientat.

- Noduri incluse — {1, 2, 3, 4, 5, 6, 7, 8}.
- Cost acumulat — 31 + 5 = 36.

### Pasul 8 · Adăugăm nodul 9

A rămas nodul 9. Îl putem conecta prin 4 — 9, cu costul 7, sau prin 1 — 9, cu costul 9.

Alegem 4 — 9.

- Toate nodurile sunt incluse.
- Cost total — 36 + 7 = 43.

### Tabelul final al execuției

| Pas | Nod adăugat | Muchie aleasă | Cost | Cost acumulat |
|---|---:|---|---:|---:|
| Inițial | 1 | — | 0 | 0 |
| 1 | 8 | 1 — 8 | 5 | 5 |
| 2 | 6 | 8 — 6 | 7 | 12 |
| 3 | 2 | 6 — 2 | 2 | 14 |
| 4 | 4 | 8 — 4 | 8 | 22 |
| 5 | 3 | 4 — 3 | 5 | 27 |
| 6 | 7 | 3 — 7 | 4 | 31 |
| 7 | 5 | 7 — 5 | 5 | 36 |
| 8 | 9 | 4 — 9 | 7 | **43** |

Arborele rezultat este

```mermaid
flowchart LR
    n1((1)) ---|5| n8((8))
    n8 ---|7| n6((6))
    n6 ---|2| n2((2))
    n8 ---|8| n4((4))
    n4 ---|5| n3((3))
    n3 ---|4| n7((7))
    n7 ---|5| n5((5))
    n4 ---|7| n9((9))
```
