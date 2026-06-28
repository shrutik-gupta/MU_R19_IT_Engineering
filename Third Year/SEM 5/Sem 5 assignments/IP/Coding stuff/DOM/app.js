let text = document.getElementById('text');
let button  = document.getElementById('btn');

button.addEventListener('click', ()=>{
    text.innerHTML = "Hey! I am the changed text";
});