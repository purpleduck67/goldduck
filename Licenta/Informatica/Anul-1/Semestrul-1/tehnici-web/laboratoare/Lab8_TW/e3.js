window.onload = function() {

    // Selectați elementele:
    // - input text pentru numele rețetei
    // - input number pentru durata rețetei
    // - select pentru categoria rețetei
    // - butonul "Adaugă"
    // - butonul "Reset"
    // - lista <ul> cu id="retete"


    // Declarați un array în care veți salva toate rețetele
    // La încărcarea paginii:
    // - verificați dacă există date în localStorage
    // - dacă DA:
    //       - convertiți textul JSON în array
    //       - parcurgeți array-ul și afișați fiecare rețetă în lista <ul>
    // - dacă NU:
    //       - array-ul rămâne gol


    // Creați o funcție care afișează o rețetă în listă
    // Parametru: un obiect cu { nume, durata, categorie }
    // În această funcție:
    // - creați un element <li>
    // - adăugați în <li> textul rețetei
    // - creați un buton "Șterge" și adăugați-l în <li>
    // - adăugați un eveniment pe butonul "Șterge" care:
    //        - șterge <li>-ul din listă
    //        - șterge obiectul corespunzător din array
    //        - salvează array-ul actualizat în localStorage
    // - adăugați <li>-ul în <ul>


    // La click pe butonul "Adaugă":
    // - citiți valorile din inputuri și din select
    // - creați un obiect cu aceste date
    // - adăugați obiectul în array
    // - salvați array-ul în localStorage (convertit în JSON)
    // - afișați noua rețetă în listă prin funcția creată



    // La click pe butonul "Reset":
    // - ștergeți din localStorage lista rețetelor
    // - goliți complet lista <ul> (ștergeți toate <li>-urile)
    // - goliți array-ul (faceți-l din nou [])
};

