# Laboratorul 7 - Logică propozițională

Soluțiile sunt în `tema-lab7.hs` și folosesc reprezentarea și indicațiile din laborator. Fiecare formulă este un arbore de tip `Prop`. Frunzele sunt variabile sau constante, iar conectorii leagă subformule. Funcțiile prelucrează arborele prin potrivire de tipare.

## 1. Formulele p1, p2 și p3

`Var "P"` reprezintă variabila P, `Not` reprezintă negația, `:|:` disjuncția și `:&:` conjuncția. Parantezele din definiții păstrează gruparea din enunț.

- `p1` este adevărată doar când P și Q sunt ambele adevărate.
- `p2` este mereu falsă. Prima parte cere ca măcar una dintre P și Q să fie adevărată, iar a doua cere ca ambele să fie false.
- `p3` este mereu falsă. Prima parte cere P adevărat și cel puțin una dintre Q și R adevărată. Cu P adevărat, a doua parte cere atât Q fals, cât și R fals.

## 2. Afișarea cu Show

Instanța `Show` are câte un caz pentru fiecare constructor. Variabilele se afișează prin nume, constantele prin `F` și `T`, iar formulele compuse primesc paranteze pentru a păstra gruparea.

```haskell
show (Not (Var "P") :&: Var "Q")
```

Rezultatul este `"((~P)&Q)"`, exact ca în document.

## 3. Evaluarea unei formule

Un `Env` asociază fiecărui nume o valoare `Bool`. Pentru o variabilă, `impureLookup` caută valoarea în mediu, conform definiției din laborator. Pentru conectori, `eval` evaluează subformulele și aplică operația booleană corespunzătoare.

```haskell
eval (Var "P" :|: Var "Q") [("P", True), ("Q", False)]
```

Rezultatul este `True`. Evaluarea cu `eval` presupune un mediu complet. Dacă este necesară valoarea unei variabile absente, `impureLookup` produce o eroare. Mediile generate pentru verificările logice conțin toate variabilele formulei.

## 4. Colectarea variabilelor

Funcția locală `colecteaza` parcurge formula și adună numele variabilelor. Pentru constante întoarce lista vidă, pentru negație continuă cu subformula, iar pentru conectorii binari unește listele celor două subformule.

`nub` elimină duplicatele o singură dată, după colectare, păstrând ordinea primei apariții. De exemplu, `variabile (Var "P" :&: Var "P")` întoarce `["P"]`.

## 5. Generarea mediilor

`envs [] = [[]]` exprimă faptul că există o singură atribuire pentru zero variabile, mediul vid. Acest caz permite și evaluarea formulelor formate numai din constante.

Pentru o listă nevidă, generăm mediile variabilelor rămase și adăugăm prima variabilă cu `False`, apoi cu `True`. Lista `medii` este reutilizată pentru cele două valori. Pentru `["P", "Q"]`, ordinea valorilor este `(False, False)`, `(False, True)`, `(True, False)`, `(True, True)`, ca în enunț.

## 6. Satisfiabilitatea

`satisfiabila` combină `variabile`, `envs` și `eval`. Funcția `any` întoarce `True` imediat ce găsește un mediu în care formula este adevărată.

De exemplu, `satisfiabila p1` este `True`, iar `satisfiabila p2` și `satisfiabila p3` sunt `False`.

## 7. Validitatea

Am folosit observația din document că o formulă este validă dacă negația ei este nesatisfiabilă. Prin urmare, `valida p = not (satisfiabila (Not p))`.

Formula `Var "P" :|: Not (Var "P")` este validă. Căutarea se oprește imediat ce găsește un contraexemplu pentru validitate.

## 8. Implicația și echivalența logică

Constructorii noi sunt tratați în `Show`, `eval`, `variabile` și `evalMaybe`. Celelalte funcții îi suportă prin reutilizarea acestor funcții.

| Conector | Evaluare | Când este adevărat |
| --- | --- | --- |
| `p :->: q` | `not (eval p env) || eval q env` | Când p este falsă sau q este adevărată |
| `p :<->: q` | `eval p env == eval q env` | Când p și q au aceeași valoare |

Prioritățile alese sunt, de la cea mai mare la cea mai mică, conjuncția, disjuncția, implicația și echivalența. Toți operatorii se asociază la dreapta. Parantezele explicite pot fi folosite pentru orice altă grupare.

## 9. Echivalența a două formule

`echivalenta p q` verifică validitatea formulei `p :<->: q`. Astfel, ambele formule sunt evaluate în aceleași medii, generate pentru reuniunea variabilelor lor.

```haskell
echivalenta (Var "P" :&: Var "Q") (Not (Not (Var "P") :|: Not (Var "Q")))
echivalenta (Var "P") (Var "Q")
```

Rezultatele sunt `True` și `False`. Instanța derivată `Eq` compară structura formulelor, iar `echivalenta` compară valorile lor de adevăr în toate mediile.

## Extra - Evaluarea cu Maybe

`evalMaybe` este varianta suplimentară cu rezultat `Maybe Bool`. Căutarea unei variabile absente produce `Nothing`. Constantele și evaluările complete produc `Just False` sau `Just True`.

Operatorul `<$>` aplică o funcție valorii din `Just`, iar `<*>` combină rezultatele subformulelor. Dacă o subformulă produce `Nothing`, această lipsă se propagă în rezultatul formulei.

```haskell
evalMaybe (Var "P" :&: Var "Q") [("P", True)]
evalMaybe (Var "P" :&: Var "Q") [("P", True), ("Q", False)]
```

Rezultatele sunt `Nothing` și `Just False`. Această variantă cere valori pentru toate variabilele care apar în formulă, inclusiv când o operație booleană ar putea decide rezultatul dintr-un singur operand.

## Eficiență și rulare

Pentru n variabile distincte există 2^n medii. Metoda din laborator le poate verifica pe toate în cazul cel mai defavorabil. Evaluarea leneșă și `any` permit generarea și verificarea doar a mediilor necesare până la primul rezultat decisiv. Eliminarea duplicatelor previne generarea unor atribuiri suplimentare pentru aparițiile repetate ale aceleiași variabile.

În directorul laboratorului, pornește `ghci tema-lab7.hs`. Poți evalua direct `show p1`, `satisfiabila p1`, `valida (Var "P" :->: Var "P")` sau exemplele de mai sus.
