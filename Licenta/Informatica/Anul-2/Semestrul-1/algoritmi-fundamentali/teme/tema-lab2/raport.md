# Tema de laborator 2 · Opt soluții explicate

## Alegerea problemelor și folosirea fișierelor

Am ales opt probleme ale căror idei se construiesc din tehnici standard de grafuri și structuri de date. Aprecierea dificultății ține de numărul de concepte necesare și de cât de direct se justifică soluția. Honest Paths are limite mari, dar observația care transformă graful într-un DAG este accesibilă după Dijkstra.

| Problemă | Sursă C++ | Ideea principală | Intrare și ieșire |
|---|---|---|---|
| Curcubeu | [curcubeu.cpp](curcubeu.cpp) | Procesare inversă și săritul pozițiilor deja rezolvate | curcubeu.in, curcubeu.out |
| Rusuoaica | [rusuoaica.cpp](rusuoaica.cpp) | Kruskal, gruparea costurilor și contabilizarea vânzărilor | rusuoaica.in, rusuoaica.out |
| Apm2 | [apm2.cpp](apm2.cpp) | APM și maximul pe un drum, prin salturi binare | apm2.in, apm2.out |
| Distante | [distante.cpp](distante.cpp) | Inegalități pe muchii și accesibilitate pe egalități | distante.in, distante.out |
| Camionas | [camionas.cpp](camionas.cpp) | Transformarea rezistențelor în costuri 0 sau 1 | camionas.in, camionas.out |
| Dmin | [dmin.cpp](dmin.cpp) | Dijkstra cu limite întregi și produse exacte calculate la nevoie | dmin.in, dmin.out |
| Trilant | [trilant.cpp](trilant.cpp) | Trei parcurgeri Dijkstra și alegerea centrului | trilant.in, trilant.out |
| Honest Paths | [honest_paths.cpp](honest_paths.cpp) | Dijkstra din destinație și drum maxim într-un DAG | Intrarea și ieșirea standard |

Lanterna, Banuti, Ciclu și Coach rămân în afara selecției. Ele cer alte modele sau verificări suplimentare, precum stări cu energie, grafuri de resturi ori optimizarea unei medii.

Sursele sunt independente și folosesc C++14, fără comentarii în cod și fără biblioteci externe. Fiecare sursă are propriul main și se compilează separat. De exemplu, din directorul tema-lab2 poți executa `g++ -std=c++14 -O2 camionas.cpp -o camionas.exe`, apoi `.\camionas.exe`. Fișierul camionas.in trebuie să fie în directorul din care pornești executabilul. Pentru Honest Paths poți introduce datele în consolă sau poți folosi redirecționarea standard oferită de terminal.

## Noțiunile comune

### Relaxarea

Relaxarea înseamnă verificarea unei îmbunătățiri. Dacă distanța până la u este cunoscută, iar muchia u–v are cost w, drumul prin u propune pentru v costul d[u] + w. Dacă propunerea este mai bună, actualizăm distanța. La numărarea drumurilor ne interesează și propunerile egale cu optimul.

### Coada de priorități

Dijkstra trebuie să proceseze nodul cu cea mai mică distanță curentă. Folosim un min-heap. Când îmbunătățim distanța unui nod, introducem o stare nouă. Starea veche poate rămâne în heap. La extragere, o ignorăm dacă valoarea ei nu mai coincide cu valoarea curentă.

### Mulțimile disjuncte

O structură DSU păstrează o împărțire a nodurilor în componente. Operația gaseste identifică reprezentantul componentei, iar uneste lipește două componente diferite. Dacă două capete au deja același reprezentant, adăugarea muchiei ar crea un ciclu.

În soluțiile Kruskal folosim comprimarea drumurilor și unirea după mărime. Astfel, operațiile au cost amortizat O(α(N)), unde α crește extrem de lent. Curcubeu folosește o variantă de pointeri către succesori, unde reprezentantul are o semnificație fixă.

În surse, DSU este implementat prin doi vectori, parinte și marime, și două funcții obișnuite, gaseste și uneste. Structurile simple Muchie, Legatura, Stare și Rezultat grupează câmpuri de date, fără metode. Funcțiile care prelucrează aceste date sunt scrise separat.

### Alegerea tipurilor numerice

Un singur cost poate încăpea în int, dar suma multor costuri poate depăși limita acestuia. În Trilant și Honest Paths păstrăm distanțele în long long. În Curcubeu efectuăm înmulțirile recurenței pe 64 de biți. În Dmin, produsele pot depăși și long long. Le comparăm mai întâi prin limite întregi și calculăm numărul mare exact numai când limitele nu decid ordinea.

## 1. Curcubeu

### Ce trebuie calculat

Avem N−1 căsuțe și N−1 operații care colorează intervale. Operațiile se generează prin recurențele din enunț. Culoarea finală a unei căsuțe este cea a ultimei operații care a acoperit-o. Căsuțele neatinse rămân cu valoarea zero. [Enunțul Curcubeu](https://infoarena.ro/problema/curcubeu)

### Cum ajungem la idee

Simularea directă ar parcurge fiecare interval și ar suprascrie fiecare căsuță din el. Dacă sunt multe intervale lungi, ajungem la O(N²) operații.

Observăm însă că o căsuță are o singură culoare finală. Dacă analizăm operațiile de la ultima la prima, prima operație întâlnită care acoperă o căsuță îi fixează răspunsul definitiv. Celelalte operații, mai vechi, nu mai au de ce să o atingă.

Rămâne să găsim rapid următoarea căsuță încă nerezolvată dintr-un interval. Acesta este rolul tabloului urmator.

### Semnificația structurii

gaseste(p) întoarce cea mai mică poziție cel puțin egală cu p care nu a fost încă rezolvată. Dacă nu mai există una, întoarce santinela N. Această santinelă este în afara căsuțelor valide 1,…,N−1.

Inițial, fiecare poziție se indică pe ea însăși. După ce fixăm culoarea poziției p, o eliminăm din căutările viitoare legând-o de gaseste(p+1).

Comprimarea drumurilor scurtează lanțurile de pointeri. Funcția este iterativă, astfel încât un șir lung de poziții eliminate nu consumă stiva de apeluri.

### Pașii soluției

1. Generăm și memorăm valorile A, B și C pentru toate operațiile, în ordinea inițială.
2. Inițializăm culorile cu zero și succesorii cu pozițiile lor.
3. Luăm operațiile în ordinea N−1, N−2, …, 1.
4. Pentru fiecare, calculăm capetele intervalului folosind minimul și maximul dintre A și B.
5. Pornim de la gaseste(stanga). Cât timp poziția găsită nu depășește dreapta, îi fixăm culoarea și o eliminăm din structura pozițiilor disponibile.
6. Afișăm culorile pozițiilor 1,…,N−1.

Nu modificăm valorile A și B memorate când ordonăm capetele intervalului. Recurența trebuie generată din valorile originale ale operației precedente.

### Exemplu explicativ

Pentru a vedea efectul ordinii inverse, considerăm patru căsuțe și următoarele operații ilustrative, independente de generator.

| Operație | Interval | Culoare |
|---|---|---|
| 1 | [1,4] | roșu |
| 2 | [2,3] | albastru |
| 3 | [3,4] | verde |

Procesăm operația 3 și fixăm pozițiile 3 și 4 cu verde. La operația 2, poziția 2 primește albastru, iar poziția 3 este sărită. La operația 1 mai rămâne disponibilă numai poziția 1, care primește roșu.

Rezultatul este roșu, albastru, verde, verde. Fiecare căsuță a fost colorată efectiv o singură dată.

### De ce este corect

La procesarea unei operații i, toate operațiile ulterioare au fost deja analizate. O poziție deja eliminată a fost acoperită de o operație ulterioară și are culoarea finală corectă. O poziție încă disponibilă nu a fost acoperită de nicio operație ulterioară. Dacă operația i o acoperă, i este ultima operație relevantă pentru ea.

Pointerii către succesori elimină numai poziții rezolvate, deci nu pot sări peste un răspuns încă necunoscut.

### Complexitate și detalii de implementare

Generarea și afișarea sunt O(N). Sunt O(N) căutări de succesori și cel mult N−1 colorări. Cu comprimarea drumurilor fără unire după rang, o limită amortizată conservatoare este O(N log N). În practică, săriturile comprimate fac această variantă foarte rapidă. Memoria este O(N), aproximativ 20 MB pentru cele cinci tablouri principale de întregi când N este aproape de un milion.

Trucurile principale sunt procesarea inversă, eliminarea definitivă a unei poziții și santinela N. Produsele recurenței trebuie calculate cu 1LL înaintea înmulțirii, fiindcă aplicarea ulterioară a modulo nu repară un overflow deja produs.

## 2. Rusuoaica

### Ce trebuie calculat

Trebuie să conectăm toate stațiile. Un tunel existent poate fi folosit plătindu-i costul sau vândut încasând același cost. Un tunel nou costă A. Respectăm prioritatea explicită din enunț pentru tunelurile existente cu cost cel mult A. Costul final poate fi negativ. [Enunțul Rusuoaica](https://infoarena.ro/problema/rusuoaica)

### Modelul și observația principală

Vindem tunelurile cu cost mai mare decât A. Cu cele rămase, construim câte un arbore minim în fiecare componentă conexă. La final legăm componentele prin tuneluri noi.

Aceasta este abordarea descrisă și de explicația oficială a concursului. Prioritatea pentru tunelurile ieftine face parte din modelul problemei. [Soluția oficială Rusuoaica](https://www.infoarena.ro/fmi-no-stress-9-warmup/solutii?revision=7)

Pentru fiecare componentă a tunelurilor ieftine avem nevoie de o pădure fără cicluri. Dacă o componentă are k stații, păstrăm k−1 tuneluri. Un ciclu nu este necesar pentru conectivitate și conține un tunel care poate fi vândut.

### De ce folosim Kruskal

Kruskal examinează muchiile în ordine crescătoare a costurilor și păstrează o muchie dacă unește componente diferite. DSU detectează această situație.

În interiorul componentelor ieftine, numărul de muchii păstrate este fix. Dacă notăm cu P suma costurilor păstrate și cu S suma tuturor costurilor inițiale, contribuția tunelurilor vechi este P − (S−P), adică 2P−S. Prin urmare, minimizarea lui P prin Kruskal minimizează și această contribuție.

### Contabilizarea simplă a răspunsului

Pornim de la situația în care vindem toate tunelurile. Răspunsul inițial este minus suma costurilor lor.

Pentru un tunel de cost c pe care decidem să îl păstrăm, trebuie să corectăm două lucruri. Anulăm încasarea c presupusă inițial și plătim c pentru utilizare. Adăugăm deci 2c.

Această formulă explică linia cost_total += 2LL * cost din sursă.

### Pașii soluției

1. La citire, scădem costul fiecărui tunel din răspuns.
2. Memorăm numai tunelurile cu cost cel mult A.
3. Le grupăm după cost. Costurile sunt sub 200, astfel încât putem parcurge direct gălețile de cost în ordine.
4. Inițial, DSU are N componente.
5. Pentru fiecare tunel ieftin, încercăm să-i unim capetele.
6. Dacă unirea reușește, păstrăm tunelul, adăugăm 2c și reducem numărul de componente cu unu.
7. Dacă rămân K componente, construim K−1 tuneluri noi și adăugăm (K−1)A.

Nu trebuie să construim explicit muchii între toate perechile de stații. Pentru a uni K componente este suficient un arbore cu K−1 legături, fiecare cu același cost A.

### Exemplul oficial, interpretat

Pentru A = 5, suma costurilor inițiale este 49. Pornim cu răspunsul −49.

Sunt păstrate cinci tuneluri, cu costurile 1, 2, 2, 4 și 5. Suma lor este 14. Adăugăm 2 · 14 = 28, deci ajungem la −21.

Stația 1 rămâne separată de rest. Mai cumpărăm un tunel nou de cost 5 și obținem −16.

Același calcul poate fi făcut direct. Plătim 14 pentru tunelurile păstrate, încasăm 35 pentru cele vândute și plătim 5 pentru tunelul nou. Rezultatul este 14−35+5 = −16.

### Cazuri de urmărit

- Costurile pot fi zero. Două componente se pot uni gratuit.
- Un tunel cu cost exact A este inclus în procesarea tunelurilor prioritare.
- Graful inițial poate fi neconex.
- Răspunsul negativ este valid și reprezintă profit net.
- Nu oprim citirea ori contabilizarea după ce am ales suficiente muchii. Toate tunelurile vândute trebuie incluse în sumă.

### Complexitate

Gruparea pe costuri evită sortarea generală. Timpul este O(N + M α(N) + A), iar memoria este O(N+M). DSU păstrează numai părinții și mărimile componentelor, iar tunelurile scumpe nu sunt memorate.

## 3. Apm2

### Ce trebuie calculat

Pentru fiecare muchie nouă între două noduri date, căutăm costul întreg maxim pentru care ea apare în toate APM-urile grafului extins. Întrebările sunt independente. Graful inițial este conex. [Enunțul Apm2](https://www.infoarena.ro/problema/apm2)

### Observația care reduce problema

Construim un singur APM al grafului inițial. Între nodurile x și y există un drum unic în acel arbore. Notăm cu W costul maxim al unei muchii de pe drum.

Răspunsul este **W−1**.

Pentru a înțelege pragul, adăugăm muchia nouă în APM. Apare un ciclu format din drumul vechi x–y și muchia nouă.

- Dacă noul cost este mai mic decât W, putem înlocui o muchie de cost W și obținem un arbore strict mai ieftin decât orice APM inițial.
- Dacă noul cost este W, putem obține un arbore de același cost, însă APM-ul inițial continuă să existe fără muchia nouă.
- Dacă noul cost este mai mare decât W, drumul vechi oferă o înlocuire mai ieftină.

Condiția strictă este esențială, deoarece cerința spune „în toate APM-urile”. Un cost egal cu W nu garantează prezența.

### De ce această comparație garantează toate APM-urile

W este valoarea minimă posibilă a celui mai mare cost de pe orice drum x–y din graful inițial. Aceasta este proprietatea minimax a drumurilor dintr-un APM.

O putem justifica eliminând din APM o muchie de cost W de pe acel drum. Arborele se împarte în două părți, cu x și y separate. Orice muchie originală între aceste părți are cost cel puțin W, altfel APM-ul s-ar putea îmbunătăți.

O muchie nouă de cost strict sub W devine unica muchie de cost minim a acestei tăieturi. Proprietatea de tăietură o obligă să apară în toate APM-urile extinse. În cazul egalității, arborele inițial rămâne optim și oferă un exemplu de APM care o omite.

### Cum găsim eficient W

Un DFS separat pentru fiecare întrebare ar căuta pe arborele cu N−1 muchii. Pentru o soluție eficientă și reutilizabilă, preprocesăm salturi binare.

stramos[k][u] reprezintă strămoșul lui u aflat la 2^k muchii mai sus. maxim[k][u] este costul maxim întâlnit pe acel salt.

Un salt de lungime 2^k se compune din două salturi de lungime 2^(k−1). Strămoșul final se obține aplicând cele două salturi, iar maximul total este maximul celor două valori memorate.

### Pașii soluției

1. Sortăm muchiile inițiale după cost.
2. Construim un APM cu Kruskal și DSU.
3. Înrădăcinăm arborele în 1 și calculăm nivelurile, părinții direcți și costurile către părinți printr-o parcurgere iterativă.
4. Construim tabelele de salturi pentru lungimile 1, 2, 4, 8 și așa mai departe.
5. La o întrebare, ridicăm nodul mai adânc până la nivelul celuilalt, acumulând maximele traversate.
6. Dacă nodurile nu coincid, le ridicăm simultan prin cele mai mari salturi care le păstrează strămoșii diferiți.
7. La sfârșit, includem cele două muchii către părintele comun.
8. Afișăm maximul acumulat minus unu.

### Exemplu

APM-ul din exemplul oficial conține 1–2 cu cost 7, 1–3 cu cost 2 și 1–4 cu cost 1.

Pentru muchia propusă 2–3, drumul în arbore este 2–1–3. Maximul este 7, deci răspunsul este 6.

Pentru muchia propusă 3–4, drumul este 3–1–4. Maximul este 2, deci răspunsul este 1.

### Trucuri și cazuri-limită

- Întrebările nu modifică APM-ul pentru întrebările următoare.
- Putem folosi orice APM inițial, deoarece pragul minimax este același.
- Răspunsul se poate calcula ca zero când W = 1. Acesta este pragul întreg rezultat din formula W−1.
- Salturile trebuie să memoreze și maximul, nu numai strămoșul.
- La egalizarea nivelurilor acumulăm și costurile salturilor deja efectuate.

### Complexitate

Sortarea costă O(M log M), Kruskal O(M α(N)), preprocesarea O(N log N), iar fiecare întrebare O(log N). Totalul este O(M log M + (N+Q) log N). Memoria este O(M + N log N).

## 4. Distante

### Ce trebuie verificat

Pentru fiecare test primim un graf neorientat, o sursă și un vector de distanțe propuse. Trebuie să răspundem DA sau NU, după cum toate distanțele sunt corecte. Muchiile pot avea cost zero. [Enunțul Distante](https://infoarena.ro/problema/distante)

### De la recalculare la verificare

Putem recalcula distanțele cu Dijkstra și compara rezultatele. Pentru această cerință, putem verifica direct un certificat în timp liniar.

O distanță corectă trebuie să respecte două idei. Nu trebuie să existe vreo muchie prin care să obținem un drum mai bun, iar fiecare valoare declarată trebuie să fie realizată de un drum din sursă.

Prima condiție elimină valori prea mari față de vecini. A doua elimină valori prea mici care nu corespund niciunui drum.

### Cele trei verificări

1. Distanța declarată a sursei trebuie să fie zero.
2. Pentru fiecare muchie x–y de cost c, verificăm D[y] ≤ D[x]+c și D[x] ≤ D[y]+c.
3. Construim arce numai pe egalități. Dacă D[x]+c = D[y], introducem x → y. Dacă D[y]+c = D[x], introducem y → x. Verificăm prin BFS dacă sursa poate ajunge la toate nodurile în acest graf.

În cod, graful acestor egalități se numește strans. El reține exact pașii care realizează distanțele declarate.

### Exemplu valid

Avem muchiile 1–2 de cost 3, 2–3 de cost 2 și 1–3 de cost 8. Distanțele propuse sunt 0, 3 și 5.

Nicio muchie nu oferă o îmbunătățire a valorilor. Egalitățile creează arcele 1 → 2 și 2 → 3. BFS ajunge din 1 la toate nodurile, deci răspunsul este DA.

### De ce nu ajung doar inegalitățile

Pentru același graf, valorile 0, 0 și 0 respectă inegalitățile de pe toate muchiile. Totuși, distanțele declarate ale nodurilor 2 și 3 nu pot fi realizate. Graful egalităților nu permite accesul la ele din sursă, deci le respingem.

### Trucul important al costurilor zero

Considerăm muchiile 1–2 de cost 5 și 2–3 de cost 0, cu distanțele propuse 0, 0 și 0.

Fiecare dintre nodurile 2 și 3 are un vecin care îi justifică local distanța, prin muchia de cost zero dintre ele. Dar grupul lor nu este conectat la sursă prin egalități. Distanțele reale sunt 0, 5 și 5.

Din acest motiv, condiția „fiecare nod are un predecesor pe egalitate” este insuficientă. BFS-ul din sursă verifică existența efectivă a drumurilor, inclusiv în prezența ciclurilor de cost zero.

### Demonstrația corectitudinii

Din inegalitățile de pe muchii și D[sursa] = 0 rezultă, prin adunare de-a lungul oricărui drum de la sursă la v, că D[v] este cel mult costul acelui drum. Prin urmare, D[v] este cel mult distanța minimă reală.

Dacă BFS ajunge la v folosind arce de egalitate, relațiile se adună telescopic și arată că drumul găsit are cost exact D[v]. Distanța minimă reală este deci cel mult D[v].

Cele două inegalități în sensuri opuse demonstrează egalitatea cu distanța reală.

### Implementare, complexitate și cazuri-limită

Citirea verifică toate muchiile și păstrează numai arcele de egalitate. Dacă o condiție eșuează, citim totuși restul testului, pentru ca următorul să înceapă la poziția corectă în fișier.

Complexitatea este O(N+M) pe test, cu memorie O(N+M). Nu sortăm noduri și nu folosim heap. Pentru un singur nod, distanța zero este acceptată. Dacă T = 0, fișierul de ieșire rămâne gol. Costurile și distanțele sunt combinate pe 64 de biți.

## 5. Camionas

### Ce trebuie minimizat

Camionul are greutatea G. Un drum cu rezistență cel puțin G poate fi folosit fără modificare. Un drum cu rezistență mai mică trebuie întărit. Căutăm numărul minim de drumuri de întărit pentru a merge din 1 în N. [Enunțul Camionas](https://infoarena.ro/problema/camionas)

### Transformarea care simplifică problema

Înlocuim rezistența fiecărui drum cu un cost binar.

| Condiție | Cost nou |
|---|---:|
| rezistență ≥ G | 0 |
| rezistență < G | 1 |

Costul unui traseu este acum numărul de drumuri care necesită intervenție. Problema devine un drum minim cu ponderi 0 și 1.

Nu ne interesează cu cât trebuie mărită rezistența. Cerința numără drumurile modificate, astfel încât fiecare drum slab contribuie cu unu.

### De ce folosim BFS 0–1

BFS obișnuit minimizează numărul de muchii atunci când toate au același cost. Aici, un drum mai lung poate avea mai multe muchii gratuite și mai puține reparații.

Folosim un deque, adică o coadă în care putem introduce la ambele capete.

- O îmbunătățire printr-o muchie de cost zero este introdusă în față.
- O îmbunătățire printr-o muchie de cost unu este introdusă în spate.

Acest mecanism păstrează prioritățile necesare procesării distanțelor în ordine crescătoare, fără un heap.

### Pașii soluției

1. Citim fiecare drum și îi calculăm costul zero sau unu.
2. Punem distanța sursei la zero și celelalte distanțe la infinit.
3. Introducem sursa în fața deque-ului.
4. Extragem primul nod. Dacă fusese deja finalizat, îl sărim.
5. Îl finalizăm și încercăm să îmbunătățim vecinii.
6. Introducem vecinii îmbunătățiți în față sau în spate, după costul muchiei.
7. La sfârșit afișăm distanța lui N.

Marcarea finalizat se face la extragere. Un nod poate fi descoperit inițial cu un cost și îmbunătățit înainte de procesare. Intrările duplicate rămase în coadă sunt ignorate.

### Exemplul oficial

Greutatea este 7. Traseul 1–2–5–6 are rezistențele 8, 6 și 5, deci costurile transformate sunt 0, 1 și 1. Necesită două reparații.

Traseul 1–3–4–6 are rezistențele 7, 11 și 3, deci costurile sunt 0, 0 și 1. Necesită o reparație. Răspunsul este 1.

Observă că rezistența egală cu G este suficientă. Comparația pentru un drum slab este strictă.

### De ce este corect și cât costă

Transformarea păstrează exact obiectivul problemei. Pentru costuri 0 și 1, deque-ul prioritizează relaxările gratuite înaintea celor care adaugă unu. Ca la Dijkstra, prima extragere utilă a unui nod fixează distanța sa minimă.

O soluție minimă poate fi aleasă fără cicluri, deoarece toate costurile sunt nenegative. Astfel, numărul de reparații de pe traseu corespunde numărului de drumuri distincte care trebuie întărite.

Fiecare listă de adiacență este procesată o dată, iar fiecare relaxare reușită produce o intrare în deque. Timpul este O(N+M), iar memoria O(N+M). Dacă N = 1, răspunsul este zero.

## 6. Dmin

### Ce trebuie calculat

Costul unui drum este produsul costurilor muchiilor. Pentru fiecare nod diferit de 1, trebuie să numărăm drumurile cu produs minim din 1, modulo 104659. Toate costurile sunt cel puțin 2. [Enunțul Dmin](https://infoarena.ro/problema/dmin)

### Dijkstra poate lucra direct cu produse

Forma obișnuită a lui Dijkstra adună ponderi nenegative. Proprietatea de care are nevoie este că extinderea unui drum nu îi poate îmbunătăți costul.

Aici toate costurile sunt cel puțin 2. Dacă un drum are produsul P, după o nouă muchie cu cost c obține produsul P · c, strict mai mare decât P. Putem procesa deci nodurile în ordinea crescătoare a produselor, folosind aceeași idee de Dijkstra.

Valoarea inițială a sursei este **1**, elementul neutru al înmulțirii. Faptul că la sursă pornim cu unu este esențial.

### Cum evităm calculele lungi inutile

Fiecare drum candidat este memorat prin nodul său final, indicele stării precedente și costul ultimei muchii. Aceste informații sunt suficiente pentru a reconstrui produsul exact atunci când este necesar. Heap-ul păstrează numai indici ai acestor stări.

Pentru fiecare stare calculăm rapid un interval garantat care conține produsul. El are forma [minim · 10^exponent, maxim · 10^exponent], unde minim și maxim au cel mult nouă cifre.

La extinderea cu o muchie de cost c, înmulțim ambele capete cu c. Dacă limita superioară ajunge la zece sau mai multe cifre, împărțim limitele la zece și creștem exponentul. Limita inferioară este rotunjită în jos, iar cea superioară în sus, folosind numai operații întregi.

De exemplu, produsul 123456789012 poate fi încadrat în intervalul [123456789 · 1000, 123456790 · 1000]. El aparține sigur acelui interval.

Pentru a compara două produse A și B, verificăm mai întâi dacă limita superioară a lui A este strict sub limita inferioară a lui B. Dacă da, avem sigur A < B. Facem și verificarea în sens invers. Când intervalele se suprapun, calculăm și comparăm produsele exacte.

Încadrările sunt garantate prin operațiile întregi. Chiar și produsele care diferă cu unu sunt diferențiate corect prin calculul exact de rezervă.

### Cum calculăm produsele exacte la nevoie

Produsele unor drumuri lungi pot avea mii de cifre. Când este necesar un produs exact, implementarea îl păstrează într-un vector de blocuri de câte nouă cifre, în baza 10⁹, de la blocul cel mai puțin semnificativ la cel mai semnificativ.

De exemplu, numărul 1234567890123456789 se reprezintă prin blocurile 123456789 și 234567890 și 1, în această ordine. Reconstrucția este 123456789 + 234567890 · 10⁹ + 1 · 10¹⁸.

Avem nevoie de numai trei operații.

- Compararea a două numere. Comparăm întâi numărul blocurilor, apoi blocurile de la cel mai semnificativ spre cel mai puțin semnificativ.
- Verificarea egalității. Comparăm vectorii de blocuri.
- Înmulțirea cu un cost de muchie, care este un întreg de cel mult 10⁹. Parcurgem blocurile și transmitem transportul.

Produsul unui bloc mai mic decât 10⁹ cu un factor de cel mult 10⁹, plus transportul, încape în long long. Rezultatul este exact, fără un prag de toleranță.

Operațiile sunt funcții obișnuite. Funcția mai_mic compară doi vectori, iar inmulteste primește un vector și un factor. Egalitatea se verifică direct între vectori.

Funcția produs_exact urmărește indicii stărilor precedente până când găsește un produs deja calculat. Apoi completează produsele lipsă în ordinea corectă și le memorează pentru comparațiile următoare. Fiecare stare își calculează produsul exact cel mult o dată. Parcurgerea este iterativă.

Funcția compara folosește mai întâi limitele și apoi, dacă este necesar, produsele exacte. Structura Stare grupează datele unui drum candidat, fără metode. Expresia decltype(prioritate) indică tipul regulii de comparație folosite de heap-ul de indici.

### De ce nu folosim logaritmi în această implementare

Transformarea log(a · b) = log(a) + log(b) duce la o soluție uzuală cu Dijkstra pe sume. Dar comparația produselor se face atunci aproximativ.

Două produse întregi foarte mari pot diferi cu unu. De exemplu, 1000000000 · 999999998 este cu unu mai mic decât 999999999 · 999999999. Logaritmii lor sunt extrem de apropiați. Un epsilon poate clasifica greșit cele două drumuri ca egale.

Pentru această soluție am ales comparații garantate prin intervale întregi și calcul exact la nevoie. Astfel, cazurile ușor de separat sunt procesate rapid, iar egalitățile și produsele foarte apropiate sunt verificate exact.

### Cum numărăm drumurile

moduri[v] reține numărul de drumuri cu produsul minim cunoscut până la v. Inițial, moduri[1] = 1. În sursă, distanta[v] păstrează indicele stării care realizează acel produs, iar valoarea −1 înseamnă că nodul nu a fost încă descoperit.

Pentru o muchie u–v de cost c, creăm o stare care reprezintă candidatul d[u] · c și îi calculăm limitele. Comparația decide dacă este necesar și produsul complet.

- Dacă v nu are încă o distanță sau candidatul este mai mic, înlocuim d[v] și punem moduri[v] = moduri[u].
- Dacă produsul este egal cu d[v], adunăm moduri[u] la moduri[v], modulo 104659.
- Dacă produsul este mai mare, nu modificăm nimic.

La egalitate nu reintroducem nodul în heap. Orice predecesor de pe un drum minim până la v are produs strict mai mic decât d[v], deoarece c ≥ 2. Toate contribuțiile sunt deci primite înainte ca v să fie procesat.

### Exemplu mic

Avem muchiile 1–2 de cost 2, 1–3 de cost 3, 2–4 de cost 3 și 3–4 de cost 2.

Până la 4 există două drumuri minime. Primul are produsul 2 · 3 = 6, iar al doilea are produsul 3 · 2 = 6. După procesarea lui 2, numărul de drumuri pentru 4 este unu. După procesarea lui 3, produsul este egal și numărul devine doi.

Dacă adăugăm 4–5 de cost 7, fiecare dintre cele două drumuri poate fi continuat către 5. Astfel, și 5 are două drumuri minime, cu produsul 42.

### Corectitudine și complexitate

Înmulțirea cu un factor pozitiv păstrează ordinea produselor. Cum fiecare factor este cel puțin 2, un nod intermediar al unui drum optim are un produs strict mai mic decât produsul final. Aceasta justifică atât extragerea Dijkstra, cât și ordinea numărării.

Notăm cu L numărul maxim de blocuri de bază 10⁹. O comparație rezolvată prin limite costă O(1). Dacă toate comparațiile sunt decise astfel, timpul este O((N+M) log(N+M)), iar memoria O(N+M).

În cazul defavorabil, intervalele se suprapun frecvent și sunt necesare numerele complete. O comparație exactă sau o înmulțire lungă costă O(L), astfel că limita generală rămâne O((N+M) · L · log(N+M)) timp și O((N+M) · L) memorie. Într-un drum simplu sunt cel mult N−1 muchii, deci L este O(N) pentru limitele date. Avantajul noii variante este că plătește acest cost numai acolo unde comparațiile sunt ambigue.

Pentru N ≤ 1500 și M ≤ 2500, această reprezentare rămâne gestionabilă. Soluția folosește numai vectori și operații întregi, fără o bibliotecă de numere mari.

### Optimizările implementării exacte

Marcăm un nod ca finalizat la prima sa extragere utilă din heap. Dacă mai există stări vechi pentru el, le ignorăm verificând un singur marcaj. Heap-ul conține numai indici întregi, deci reordonarea lui nu copiază vectori de cifre.

Nu relaxăm către vecinii deja finalizați. Pentru o muchie neorientată, numai prima dintre cele două extremități procesate mai poate propune un drum util către cealaltă. Creăm astfel cel mult o stare candidată pentru fiecare muchie. Un vecin deja finalizat nu mai poate primi un drum optim nou de la nodul curent, deoarece înmulțirea cu un cost de cel puțin doi crește strict produsul.

La o îmbunătățire actualizăm numai indicele distanței și introducem indicele candidatului în heap. Un produs exact calculat rămâne în starea lui și este reutilizat. Produsele egale pot fi extrase în orice ordine, deoarece nu există o muchie de cost minim între două noduri cu același produs.

Pe un lanț, unde nu apar comparații ambigue între drumuri concurente, nu trebuie construite deloc produsele cu mii de cifre. Pentru drumuri egale sau foarte apropiate rămâne disponibilă comparația exactă.

Într-o măsurare locală cu 40 de execuții pe un lanț de 1.500 de noduri, varianta anterioară a consumat 0,386 secunde CPU și a efectuat 59.960 de înmulțiri de numere mari. Varianta cu limite a consumat 0,075 secunde CPU și nu a necesitat nicio înmulțire de numere mari. Îmbunătățirea de aproximativ cinci ori se referă la acest caz măsurat. Cazurile cu multe egalități folosesc în continuare comparația exactă.

## 7. Trilant

### Ce trebuie construit

Căutăm un nod X și trei lanțuri de la X la A, B și C, cu cost total minim. Cele trei lanțuri trebuie să aibă în comun numai nodul X. Trebuie afișat atât costul, cât și fiecare lanț în ordinea de la X spre terminalul său. Costurile muchiilor sunt strict pozitive. [Enunțul Trilant](https://infoarena.ro/problema/trilant)

### Observația inițială

Dacă am ști centrul X, am vrea ca drumurile până la A, B și C să fie cât mai scurte. Calculăm deci trei tablouri de distanțe.

- dA[v] este distanța de la A la v.
- dB[v] este distanța de la B la v.
- dC[v] este distanța de la C la v.

Graful este neorientat, deci aceste valori sunt și distanțele de la v spre terminalele respective.

Pentru fiecare v calculăm F(v) = dA[v] + dB[v] + dC[v]. Alegem un nod X care minimizează F.

### Întrebarea importantă despre disjuncție

Trei drumuri minime alese către un nod oarecare pot avea intersecții în afara acelui nod. Trebuie să justificăm de ce alegerea unui minim global al sumei rezolvă această condiție.

Presupunem că două dintre drumurile minime care pornesc din X au în comun un alt nod Y. Notăm cu t distanța dintre X și Y. Fiindcă Y se află pe ambele drumuri minime, mutarea centrului în Y scade fiecare dintre cele două distanțe către terminalele lor cu exact t.

Distanța către al treilea terminal poate crește cu cel mult t, prin inegalitatea triunghiului. Suma totală scade deci cu cel puțin t. Deoarece toate costurile sunt strict pozitive și Y este diferit de X, avem t > 0.

Aceasta contrazice alegerea lui X ca minim global al lui F. Prin urmare, drumurile minime reconstruite pentru un astfel de centru nu pot avea un alt nod comun.

### Pașii soluției

1. Executăm Dijkstra din A și păstrăm distanțele și părinții.
2. Repetăm din B.
3. Repetăm din C.
4. Pentru fiecare nod, adunăm cele trei distanțe.
5. Alegem un centru cu suma minimă.
6. Pentru fiecare dintre cele trei parcurgeri, pornim din centru și urmărim părinții până la sursa acelei parcurgeri.
7. Afișăm costul și cele trei liste, fiecare precedată de numărul ei de noduri.

Părinții au deja sensul potrivit pentru afișare. Dacă Dijkstra a pornit din A, urmărirea părinților din X produce X, …, A.

### Exemplu

În exemplul oficial avem un centru 4 legat de 1, 2 și 3 prin muchii de cost unu. Terminalele sunt 1, 2 și 3.

Pentru centrul 4, suma distanțelor este 1+1+1 = 3. Lanțurile sunt 4–1, 4–2 și 4–3. Ele au în comun numai nodul 4.

Un lanț poate avea un singur nod dacă centrul coincide cu terminalul său. Costul acelui lanț este zero.

### De ce suma minimă este chiar răspunsul

Orice trilanț cu centrul Y are cost cel puțin dA[Y] + dB[Y] + dC[Y], deoarece fiecare lanț este cel puțin la fel de scump ca un drum minim. Deci minimul lui F este o limită inferioară pentru orice soluție.

Pentru un centru care minimizează F, demonstrația de mai sus garantează că drumurile minime reconstruite sunt disjuncte în afara centrului. Ele realizează limita inferioară și formează o soluție optimă.

### Trucuri și complexitate

- Sumele pot depăși int. Folosim long long.
- Părintele se actualizează numai la îmbunătățire strictă. Costurile pozitive garantează că distanțele scad strict când urmărim părinții.
- Nu avem nevoie să încercăm separat toate combinațiile de trei lanțuri.
- Refolosim același graf pentru cele trei parcurgeri și păstrăm trei perechi de tablouri.
- Graful poate avea noduri în afara componentei terminalelor. Soluția este garantată, iar centrul optim va avea toate cele trei distanțe finite.

Trei parcurgeri Dijkstra au împreună complexitatea O((N+M) log(N+M)). Alegerea centrului și reconstrucția sunt O(N). Memoria este O(N+M).

## 8. Honest Paths

### Ce înseamnă un drum honest

Destinația este nodul N. Un drum este admis dacă, la fiecare pas, distanța minimă reală până la N scade strict. Dintre toate aceste drumuri căutăm unul cu suma ponderilor maximă. Nodul de pornire poate fi oricare. Trebuie afișate lungimea și nodurile drumului. [Enunțul Honest Paths](https://kilonova.ro/problems/3971)

### Două tipuri de valori care trebuie deosebite

d[u] este distanța minimă de la u la N. Ea decide dacă un pas este permis.

lungime[u] este costul maxim al unui drum honest care începe în u și se termină în N. Ea este valoarea pe care o optimizăm.

O muchie u–v poate fi folosită de la u la v dacă d[u] > d[v]. Nu trebuie ca muchia să aparțină unui drum minim. Această libertate permite existența unui drum honest mai lung decât drumul minim.

### Transformarea în DAG

Executăm Dijkstra din N, deoarece graful este neorientat. Apoi interpretăm fiecare muchie ca o posibilă tranziție numai în sensul descăderii stricte a distanței.

Un ciclu de tranziții ar cere o succesiune de distanțe strict descrescătoare care se întoarce la valoarea inițială. Acest lucru este imposibil. Graful tranzițiilor este deci un DAG.

Muchiile dintre noduri cu distanțe egale nu pot fi folosite în niciun sens. Nu construim explicit un graf separat, ci verificăm condiția când parcurgem vecinii.

### Dinamica pentru drumul maxim

Nodul N are lungime[N] = 0. Pentru celelalte noduri, calculăm

**lungime[u] = maximul dintre cost(u,v) + lungime[v], pentru vecinii v cu d[v] < d[u].**

Pentru a calcula u, trebuie să cunoaștem deja răspunsurile nodurilor cu distanță mai mică. Le procesăm deci în ordine crescătoare a lui d.

O parcurgere Dijkstra extrage stările valide exact în această ordine. Memorăm ordinea extragerilor și o refolosim la dinamică. Astfel, evităm o sortare separată.

### Reconstrucția

Când un vecin v îmbunătățește lungime[u], memorăm urmator[u] = v. După calcul, alegem nodul start cu lungime maximă și urmărim succesorii până la N.

Deoarece distanțele scad strict, drumul nu repetă noduri. Orice nod diferit de N are un vecin cu distanță mai mică pe un drum minim, deci poate continua până la destinație.

### Exemplul care explică diferența față de un drum minim

Considerăm exemplul cu muchiile 1–2 de cost 10, 2–3 de cost 1, 3–4 de cost 1 și 1–4 de cost 3. Destinația este 4.

| Nod | Distanță minimă până la 4 |
|---|---:|
| 4 | 0 |
| 3 | 1 |
| 2 | 2 |
| 1 | 3 |

Putem parcurge 1–2–3–4, deoarece distanțele sunt 3, 2, 1 și 0, strict descrescătoare. Costul drumului este însă 10+1+1 = 12.

Muchia 1–4 oferă un drum mai scurt, de cost 3. Cerința cere maximul între drumurile care respectă scăderea distanțelor, astfel că alegem costul 12.

Dinamica procesează 4, apoi 3, apoi 2, apoi 1. Obține lungimile 0, 1, 2 și 12. În nodul 1, continuarea prin 2 produce 12, iar continuarea directă în 4 produce 3.

### Demonstrația corectitudinii

Orice drum honest din u începe printr-un vecin v cu distanță strict mai mică. După prima muchie, restul este un drum honest din v. Dacă răspunsurile vecinilor mai apropiați sunt corecte, alegerea maximului tuturor continuărilor produce răspunsul corect pentru u.

Procesarea în ordine crescătoare a distanțelor permite aplicarea acestei observații prin inducție, pornind de la N. Alegerea maximului peste toate nodurile tratează toate posibilitățile pentru punctul de pornire.

### Trucuri și complexitate

- Folosim comparația strictă d[v] < d[u].
- Nu impunem ca start să fie nodul 1.
- În prima linie afișăm suma costurilor și numărul de noduri ale drumului.
- Folosim long long atât pentru distanțe, cât și pentru lungimea maximă.
- Nu folosim recursie, pentru a putea gestiona și un lanț de sute de mii de noduri.
- Intrarea și ieșirea sunt standard, spre deosebire de celelalte șapte probleme.

Dijkstra costă O((N+M) log(N+M)), dinamica O(N+M), iar reconstrucția O(N). Memoria este O(N+M).

## Cum recunoști tehnica potrivită într-o problemă nouă

| Indiciu din cerință | Întrebarea de pus | Tehnica din această temă |
|---|---|---|
| Multe suprascrieri, dar se cere numai rezultatul final | Pot procesa operațiile invers și fixa fiecare răspuns o singură dată? | Curcubeu |
| Trebuie conectate toate nodurile cu cost minim | Pot reduce alegerile la o pădure minimă și uniri de componente? | Rusuoaica |
| Adaug o muchie într-un arbore și apare un ciclu | Care este cea mai scumpă muchie de pe drumul existent? | Apm2 |
| Primesc deja distanțele și trebuie să le verific | Pot verifica optimalitatea local și existența drumurilor global? | Distante |
| Fiecare pas este gratuit sau necesită o intervenție | Pot transforma ponderile în zero și unu? | Camionas |
| Costul este un produs, iar factorii depășesc unu | Extinderea păstrează monotonia necesară pentru Dijkstra? | Dmin |
| Trei terminale trebuie unite printr-un singur centru | Pot calcula distanțe din terminale și minimiza suma? | Trilant |
| O valoare scade strict la fiecare pas | Pot orienta tranzițiile într-un DAG și calcula o dinamică? | Honest Paths |

## Verificarea soluțiilor

Cele opt surse au fost compilate local cu C++14, optimizarea O2 și opțiunile de avertizare Wall, Wextra și Wpedantic, fără avertismente.

Au trecut toate exemplele oficiale și câte 25 de runde de teste aleatorii pentru fiecare problemă. Pe cazurile mici, verificările au folosit simularea directă, enumerarea submulțimilor de muchii sau a drumurilor și calcule independente ale distanțelor. Pentru Trilant și Honest Paths s-au verificat și nodurile drumurilor reconstruite, suma costurilor și condițiile de validitate.

Au fost verificate separat două situații importante. La Distante, un grup legat prin costuri zero nu trebuie acceptat dacă nu este accesibil din sursă prin egalități. La Dmin, două produse care diferă cu unu trebuie comparate exact.

După optimizarea cu limite întregi, Dmin a fost verificat suplimentar pe 80 de cazuri oficiale, aleatorii și construite pentru produse egale sau foarte apropiate. Rezultatele au coincis cu o implementare independentă cu întregi exacți. Au trecut și un lanț de 1.500 de noduri, un graf cu prefix lung comun drumurilor și un graf cu 2.400 de muchii și multe drumuri minime egale.

Testele mari au inclus aproape un milion de căsuțe la Curcubeu, 400.000 de tuneluri la Rusuoaica, 100.000 de muchii la Apm2, zece grafuri de câte 100.000 de muchii la Distante, 100.000 de muchii la Camionas, un lanț de 1.500 de noduri la Dmin, 250.000 de muchii la Trilant și 500.000 de noduri și muchii la Honest Paths. S-au verificat și sume care depășesc 32 de biți și numărări care necesită modulo.

Aceste rezultate sunt verificări locale. Punctajul și încadrarea exactă în resursele evaluatorului se confirmă prin trimiterea surselor pe platformele problemelor.
