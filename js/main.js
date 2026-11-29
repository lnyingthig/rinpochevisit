const b=document.getElementById("menu"),n=document.getElementById("nav");
b.addEventListener("click",()=>{const o=n.classList.toggle("open");b.setAttribute("aria-expanded",o)});
