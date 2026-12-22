window.onload = function(){

    let text=document.getElementById("cuvant");
    let select=document.getElementById("limba");
    let buton=document.getElementById("traducere");
    let div=document.getElementById("rezultat");

    buton.onclick=function()
    {
        let cuvant=text.value;
        let optiune=select.value;

        let http_req=new XMLHttpRequest();
        http_req.open('GET',"dictionar.json",true);
        http_req.onload=function()
        {
            if(http_req.status==200)
            {
                let dict=JSON.parse(http_req.responseText);
                let traducere="empty";
                for(let data of dict)
                {
                    if (data.cuvant==cuvant)
                    {
                        //console.log(data.traducere[limba]);
                        traducere=data[optiune];   
                    }
                    else{
                        alert("nu am cuvantul in dictionar");
                    }
                }
                div.innerHTML=traducere;

            }
            else{
                alert("eroare bai");
            }

        }
        http_req.send();


    }



}
