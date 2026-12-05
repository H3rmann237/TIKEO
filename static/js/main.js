// ===== Menu mobile =====
const btn = document.getElementById("menu-btn"); 
const menu = document.getElementById("menu"); 

if (btn && menu) {  
    btn.addEventListener("click", () => {
        menu.classList.toggle("hidden");  
        menu.classList.toggle("flex"); 
    });
}

document.querySelectorAll("[data-flash]").forEach((el) => {  
  setTimeout(() => el.remove(), 5000); 
});