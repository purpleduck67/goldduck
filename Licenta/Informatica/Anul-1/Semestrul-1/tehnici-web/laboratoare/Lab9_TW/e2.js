window.onload = function(){

    let select=document.getElementById("categorie");
    let section=document.getElementById("section");

    select.onchange=function()
    {
        //section.innerHTML="";
        let categoria_selectata=select.value;

        let http_req=new XMLHttpRequest();
        http_req.open('GET',`${categoria_selectata}.json`,true);
        http_req.onload=function()
        {
        if(http_req.status==200)
        {
            let date=JSON.parse(http_req.responseText);
            //alert(date)
            for( let carte of date)
            {
                let figure=document.createElement("figure");
                section.appendChild(figure);        
                let img=document.createElement("img");
                img.src=`poze ${carte.sursa}`;
                img.alt="o poza";
                figure.appendChild(img)                   
            }

        }
        else
        {
            alert("nu mere"+ http_req.status);
        }
        }
        http_req.send();
    }

 
}
