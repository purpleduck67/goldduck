# Adaugă un material

## Din browser

1. În GitHub, mergi la **Issues → New issue → Adaugă un material**.
2. Scrie titlul și alege domeniul, anul, semestrul și tipul. Completează anul universitar, seria sau grupa și titularul, dacă le cunoști.
3. Atașează fișierul ori adaugă linkul în câmpul **Fișier sau link**. Pune fișierul mare la sursa originală și adaugă un link care poate fi deschis de colegii cărora li se adresează materialul.
4. Trimite propunerea. GitHub Actions sugerează dosarul, iar un administrator verifică încadrarea și creditele înainte să adauge materialul în arhivă.

Atașamentele unui issue deschis într-un repository public sunt accesibile public. Adaugă materiale proprii, materiale pe care le poți redistribui sau linkuri către sursele publice originale. Verifică dacă documentul conține date personale înainte să îl atașezi. [Documentația GitHub pentru atașamente](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files).

## Structură

Un material intră, de regulă, în `Licenta/<Domeniu>/Anul-<n>/Semestrul-<n>/<disciplina>/<tip>/`. Folosește dosarul existent al disciplinei cum apare în index. Convențiile de tip sunt `cursuri`, `seminarii`, `laboratoare`, `examene`, `modele-de-examen`, `teme`, `colocvii`, `modele-de-colocviu`, `teste` și `proiecte`.

- **Examen** înseamnă un subiect dat, un barem sau o restanță documentată. **Model de examen** înseamnă un model, o simulare sau un set de recapitulare. Pune subiectele practice identificate ca atare în colocvii și lucrările de evaluare în teste.
- Scrie anul calendaristic sau universitar în numele fișierului dacă apare la sursă. Adaugă seria sau grupa în numele fișierului când apare în material. De exemplu, `seria 13` sau `grupa 133`. Pentru anii II–III la Matematică, notează și specializarea.
- Dacă materia s-a mutat, a fost redenumită sau a ieșit din plan, păstrează semestrul original sub `arhiva-curriculara/<promotie-sau-an>/`. Adaugă în indexul semestrului actual o trimitere când legătura este confirmată.
- Pentru un link, scrie în index titlul, tipul, autorul sau sursa, perioada, grupa ori seria și capitolele relevante când sunt cunoscute.

Poți face și un pull request direct cu fișierul sau linkul. GitHub permite încărcarea din browser prin **Add file → Upload files**. [Documentația pentru încărcare](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).

## Activarea formularului

Încarcă directorul de lucru într-un repository GitHub cu **Issues** și **Actions** active. Formularul și workflow-ul trebuie să fie pe ramura implicită. Workflow-ul comentează pe issue cu dosarul propus și are nevoie de acces de scriere la Issues. Revizia și adăugarea materialului se fac apoi prin pull request.
