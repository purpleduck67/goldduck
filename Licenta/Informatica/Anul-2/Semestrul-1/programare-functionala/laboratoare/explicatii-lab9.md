# Explicații pentru laboratorul 9

Clasa `Collection` descrie colecții de perechi cheie și valoare. Aceleași operații pot fi folosite atât pentru o listă de perechi, cât și pentru un arbore binar de căutare. Soluțiile sunt în `tema-lab9.hs`, inclusiv exercițiul suplimentar `balance`.

## Exercițiul 1 Definițiile implicite

`keys` aplică `fst` fiecărei perechi obținute prin `toList`, iar `values` aplică `snd`. Astfel, ambele instanțe pot folosi aceleași definiții.

`fromList` pornește de la `empty` și inserează perechile de la stânga la dreapta. Am ales ca, pentru o cheie repetată, ultima valoare din lista de intrare să fie păstrată. `List.foldl'` evaluează acumulatorul la fiecare pas, evitând acumularea unui lanț de apeluri amânate ale operației de pliere.

`Ord key` permite compararea cheilor. Căutarea întoarce `Just valoare` pentru o cheie prezentă și `Nothing` pentru una absentă.

## Exercițiul 2 Instanța PairList

`PairList` învelește o listă de perechi, iar `getPairList` extrage lista.

| Operație | Implementare |
| --- | --- |
| `empty` | Lista vidă |
| `singleton` | O listă cu perechea primită |
| `insert` | Șterge aparițiile cheii și pune noua pereche la început |
| `clookup` | Caută cheia folosind `lookup` |
| `delete` | Elimină perechile cu cheia dată folosind `filter` |
| `toList` | Extrage lista prin `getPairList` |

Inserarea reutilizează `delete`. Prin operațiile clasei, fiecare cheie are o singură valoare. Lista păstrează la început perechea inserată cel mai recent.

```haskell
lista = fromList [(1, "unu"), (2, "doi"), (1, "nou")] :: PairList Int String
clookup 1 lista
toList lista
toList (delete 1 lista)
```

Rezultatele celor trei expresii sunt `Just "nou"`, `[(1,"nou"),(2,"doi")]` și `[(2,"doi")]`.

## Exercițiul 3 Instanța SearchTree

`Empty` reprezintă arborele vid. Un `BNode` conține subarborele stâng, cheia, valoarea opțională și subarborele drept. Cheile mai mici sunt în stânga, iar cele mai mari în dreapta.

Pentru `insert`, `clookup` și `delete`, cheia căutată se compară cu cheia nodului. Dacă este mai mică, continuăm în stânga. Dacă este mai mare, continuăm în dreapta. La egalitate, efectuăm operația asupra nodului curent.

`insert` creează un nod cu `Just valoare` dacă ajunge la `Empty`. Pentru o cheie existentă, actualizează valoarea. Acest lucru reactivează și un nod șters anterior.

`delete` înlocuiește valoarea cu `Nothing`, conform cerinței laboratorului. Structura arborelui și subarborii nodului sunt păstrați, astfel încât celelalte chei rămân accesibile. Ștergerea unei chei absente păstrează conținutul colecției.

`toList` parcurge arborele în ordinea stânga, nod, dreapta și omite nodurile cu valoarea `Nothing`. Folosește o listă cu rezultatul rămas, fără concatenări repetate cu `++`. Lista rezultată este ordonată crescător după cheie. Definițiile implicite `keys` și `values` includ astfel numai elementele active.

```haskell
arbore = fromList [(3, "trei"), (1, "unu"), (2, "doi")] :: SearchTree Int String
toList arbore
clookup 3 (delete 3 arbore)
toList (delete 3 arbore)
```

Rezultatele sunt `[(1,"unu"),(2,"doi"),(3,"trei")]`, `Nothing` și `[(1,"unu"),(2,"doi")]`.

## Extra Echilibrarea arborelui

`balance` obține lista ordonată a elementelor active și construiește un arbore nou. Am ales ca nodurile marcate cu `Nothing` să fie eliminate la această reconstrucție.

Funcția locală `construieste` primește numărul de elemente necesare și lista disponibilă. Întoarce arborele construit și perechile rămase. Pentru un arbore cu `n` elemente, construiește mai întâi subarborele stâng din `n div 2` elemente, ia următoarea pereche ca rădăcină și construiește subarborele drept din restul necesar.

Dimensiunile celor doi subarbori diferă cu cel mult unu. Aplicând aceeași regulă recursiv, obținem un arbore echilibrat. Lista este consumată succesiv, iar fiecare pereche devine exact un nod. Arborele vid și arborele care conține numai noduri șterse produc `Empty`.

## Complexitate și rulare

Pentru `PairList`, căutarea, ștergerea și inserarea au timp liniar în numărul de perechi, în cazul cel mai defavorabil.

Pentru `SearchTree`, inserarea, căutarea și ștergerea au timp `O(h)`, unde `h` este înălțimea arborelui. Într-un arbore echilibrat, înălțimea este logaritmică. Inserările obișnuite pot produce un arbore degenerat, cu înălțime liniară. Marcarea unui nod ca șters costă constant după găsirea lui.

Parcurgerea `toList` și operația completă `balance` au timp `O(m)`, unde `m` include toate nodurile arborelui inițial, inclusiv cele șterse. Arborele rezultat conține doar perechile active. Construirea cu `fromList` poate avea timp pătratic atât pentru listă, cât și pentru un arbore care degenerează.

Din directorul laboratorului, rulează `ghci tema-lab9.hs`. Introdu definițiile `lista` și `arbore` de mai sus, apoi evaluează expresiile. Anotarea tipului la `fromList`, `empty` sau `singleton` stabilește ce implementare a colecției folosești.
