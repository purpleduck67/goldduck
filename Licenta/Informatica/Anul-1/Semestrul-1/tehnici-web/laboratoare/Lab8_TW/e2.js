window.onload = function() {
    let id_nume=document.getElementById("nume");
    let id_varsta=document.getElementById("varsta");
    let id_email=document.getElementById("email");
    let id_buton=document.getElementById("salveaza");
    let id_info=document.getElementById("informatii");
    // Selectați inputurile, butonul si divul
    // - nume
    // - email
    // - vârstă
    // - butonul "Salvează detaliile"
    // - div-ul în care afișăm informațiile
    
    const user_data=JSON.parse(localStorage.getItem("data"));
    if (user_data)
    {
        id_info.textContent=JSON.stringify(user_data,null,2);
        id_nume.value=user_data.id_nume;
        id_email.value=user_data.id_email;
        id_varsta.value=user_data.id_varsta;
    }

    let div=document.createElement("div");
    contentToLoad=div.innerHTML=`<p> Nume:+${nume}+</p><p> Varsta:+${varsta}+</p><p> Email:+${email}+</p`;


    id_buton.addEventListener("click",function(){
        const user={
            nume:id_nume.value,
            varsta:Number(id_varsta.value),
            email:id_email.value
        };

    localStorage.setItem("data",id_info.prepend(contentToLoad));
    id_info.textContent=contentToLoad;
});


    // La încărcarea paginii:
    // - verificați dacă există date în localStorage
    // - dacă există, convertiți din JSON în obiect
    // - afișați datele în div ca lista sau paragrafe


    // La click pe buton:
    // - citiți valorile din cele trei inputuri
    // - creați un obiect cu aceste date
    // - salvați obiectul în localStorage (convertit în JSON)
    // - afișați alert "Datele au fost salvate!"
    // - afișați obiectul în div

};

