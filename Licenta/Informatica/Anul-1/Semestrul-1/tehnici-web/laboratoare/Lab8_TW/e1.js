window.onload = function() {

    let id_mesaj=document.getElementById("mesaj");
    //mesaj=id_mesaj.value();
    let id_buton=document.getElementById("salveaza");
    let paragraf=document.querySelector(".afiseaza");

    // Selectați elementele din pagină:
    // - inputul pentru mesaj (#mesaj)
    // - butonul "Salvează mesaj" (#salveaza)
    // - paragraful în care afișăm mesajul (.afiseaza)
    
    let mesaj=localStorage.getItem("text");
    if (mesaj!=null)
    {
        paragraf.textContent=mesaj;
    }

    // La încărcarea paginii:
    // - verificați dacă există un mesaj salvat în localStorage
    // - dacă există, afișați-l în paragraful corespunzător

    function adauga(event)
    {
        localStorage.setItem("mesaj",id_mesaj.value);
        paragraf.textContent=id_mesaj.value;
        alert("Mesajul a fost salvat!");
        event.stopPropagation();
    // La click pe butonul "Salvează mesaj":
    // - preluați textul din input (value)
    // - salvați mesajul în localStorage
    // - actualizați paragraful cu mesajul nou
    // - afișați alert "Mesajul a fost salvat!"
    // - opriți propagarea evenimentului ca să nu se declanșeze click-ul pe body
    

    }
    id_buton.onclick=adauga;
    let body=document.body;
    body.onclick=function()
    {

    localStorage.removeItem("mesaj");
    paragraf.textContent="Niciun  mesaj salvat inca";
    // La click pe body:
    // - ștergeți mesajul din localStorage
    // - actualizați paragraful cu mesajul inițial (ex. "Nici un mesaj salvat")
    }
};

