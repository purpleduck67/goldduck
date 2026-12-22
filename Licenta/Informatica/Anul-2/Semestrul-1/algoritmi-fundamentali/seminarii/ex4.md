## Exercitiul 4

Sunt familiar cu algoritmul pe o scara de 2/5. Am folosit materialele de curs si tutoriale de pe youtube in rezolvarea exercitiului 

[link yt](https://www.youtube.com/watch?v=OViaWp9Q-Oc&list=PLDV1Zeh2NRsDGO4--qE8yH72HFL1Km93P&index=39)

Totusi, in redactare pentru a afisa frumos tabelele in markdown am folosit Gemini.

### Situatia initiala

Toate fluxurile sunt zero, deci capacitatile reziduale sunt capacitatile originale.

| Nod | Arce reziduale de iesire |
|---|---|
| 1 | 1 → 8 (5), 1 → 9 (9) |
| 2 | — |
| 3 | 3 → 5 (7), 3 → 7 (4) |
| 4 | 4 → 3 (5) |
| 5 | 5 → 7 (5) |
| 6 | 6 → 2 (2), 6 → 3 (9) |
| 7 | — |
| 8 | 8 → 4 (8), 8 → 6 (7) |
| 9 | 9 → 4 (7) |

### Prima augmentare · BFS din 1

Coada contine initial numai nodul 1. In tabel, partea din stanga a cozii este procesata prima.

| Nod procesat | Noduri nou descoperite | Coada dupa procesare |
|---|---|---|
| 1 | 8, 9 | 8, 9 |
| 8 | 4, 6 | 9, 4, 6 |
| 9 | Niciunul, deoarece 4 este deja descoperit | 4, 6 |
| 4 | 3 | 6, 3 |

Am descoperit destinatia, deci putem opri cautarea. Refacand drumul prin parintii BFS, obtinem

**1 → 8 → 4 → 3**.

Capacitatile de pe drum sunt 5, 8 si 5. Sporul este

**Δ₁ = min(5, 8, 5) = 5**.

Actualizam rezidualul

| Arc folosit | Capacitate inainte | Capacitate dupa | Capacitate inversa dupa |
|---|---:|---:|---|
| 1 → 8 | 5 | 0 | 8 → 1 are 5 |
| 8 → 4 | 8 | 3 | 4 → 8 are 5 |
| 4 → 3 | 5 | 0 | 3 → 4 are 5 |

Fluxul total a crescut de la 0 la **5**.

### Graful rezidual dupa prima augmentare

| Nod | Arce reziduale de iesire |
|---|---|
| 1 | 1 → 9 (9) |
| 2 | — |
| 3 | 3 → 4 (5), 3 → 5 (7), 3 → 7 (4) |
| 4 | 4 → 8 (5) |
| 5 | 5 → 7 (5) |
| 6 | 6 → 2 (2), 6 → 3 (9) |
| 7 | — |
| 8 | 8 → 1 (5), 8 → 4 (3), 8 → 6 (7) |
| 9 | 9 → 4 (7) |

Arcul 4 → 8 este inversul arcului original 8 → 4. El va permite reorganizarea primului flux.

### A doua augmentare · BFS pe rezidualul actualizat

Resetam marcajele BFS si pornim din nou din 1.

| Nod procesat | Noduri nou descoperite | Coada dupa procesare |
|---|---|---|
| 1 | 9 | 9 |
| 9 | 4 | 4 |
| 4 | 8, prin arcul invers | 8 |
| 8 | 6; nodurile 1 si 4 sunt deja descoperite | 6 |
| 6 | 2, apoi 3 | 2, 3 |

Am descoperit destinatia. Drumul de augmentare este

**1 → 9 → 4 → 8 → 6 → 3**.

| Arc rezidual de pe drum | Capacitate disponibila |
|---|---:|
| 1 → 9 | 9 |
| 9 → 4 | 7 |
| 4 → 8 | 5 |
| 8 → 6 | 7 |
| 6 → 3 | 9 |

Sporul este

**Δ₂ = min(9, 7, 5, 7, 9) = 5**.

### Cum interpretam folosirea arcului invers

La prima augmentare am trimis 5 unitati pe 8 → 4. Acum folosim 4 → 8 in rezidual, ceea ce anuleaza acele 5 unitati. Fluxul pe arcul original 8 → 4 revine la zero.

Cele 5 unitati care pleaca din 1 spre 8 sunt redirectionate pe 8 → 6 → 3. In acelasi timp, alte 5 unitati pleaca din 1 pe 1 → 9 → 4 si alimenteaza arcul 4 → 3.

Astfel, fluxul final va folosi doua drumuri originale, fiecare cu cate 5 unitati.

- 1 → 8 → 6 → 3.
- 1 → 9 → 4 → 3.

Aceasta explica de ce trebuie pastrate si arcele inverse in graful rezidual. Ele permit corectarea alegerilor anterioare.

### Actualizarea rezidualului dupa a doua augmentare

| Arc rezidual folosit | Capacitate inainte | Capacitate dupa | Capacitate pe sensul opus dupa |
|---|---:|---:|---|
| 1 → 9 | 9 | 4 | 9 → 1 are 5 |
| 9 → 4 | 7 | 2 | 4 → 9 are 5 |
| 4 → 8 | 5 | 0 | 8 → 4 are 8 |
| 8 → 6 | 7 | 2 | 6 → 8 are 5 |
| 6 → 3 | 9 | 4 | 3 → 6 are 5 |

Capacitatea reziduala a lui 8 → 4 revine la 8, deoarece fluxul original de pe acest arc a fost anulat complet.

Fluxul total devine **5 + 5 = 10**.

### Graful rezidual dupa a doua augmentare

| Nod | Arce reziduale de iesire |
|---|---|
| 1 | 1 → 9 (4) |
| 2 | — |
| 3 | 3 → 4 (5), 3 → 5 (7), 3 → 6 (5), 3 → 7 (4) |
| 4 | 4 → 9 (5) |
| 5 | 5 → 7 (5) |
| 6 | 6 → 2 (2), 6 → 3 (4), 6 → 8 (5) |
| 7 | — |
| 8 | 8 → 1 (5), 8 → 4 (8), 8 → 6 (2) |
| 9 | 9 → 1 (5), 9 → 4 (2) |

### Ultimul BFS · Verificarea opririi

Pornind din 1, descoperim 9, apoi 4. Din 4 putem merge numai la 9, care este deja descoperit.

Nodurile accesibile in rezidual sunt **{1, 9, 4}**. Destinatia 3 nu mai este accesibila, deci nu exista un nou drum de augmentare.

### Fluxul final pe arcele originale

| Arc original | Flux final | Capacitate |
|---|---:|---:|
| 1 → 8 | 5 | 5 |
| 1 → 9 | 5 | 9 |
| 8 → 4 | 0 | 8 |
| 8 → 6 | 5 | 7 |
| 9 → 4 | 5 | 7 |
| 4 → 3 | 5 | 5 |
| 6 → 3 | 5 | 9 |
| 6 → 2 | 0 | 2 |
| 3 → 5 | 0 | 7 |
| 3 → 7 | 0 | 4 |
| 5 → 7 | 0 | 5 |
