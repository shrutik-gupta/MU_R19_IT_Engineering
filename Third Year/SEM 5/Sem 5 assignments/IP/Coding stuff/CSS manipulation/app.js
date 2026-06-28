let red = document.getElementById('red');
let yellow = document.getElementById('yellow');
let green = document.getElementById('green');

red.addEventListener('click', ()=>{
    document.body.style.backgroundColor = 'red';
});
yellow.addEventListener('click', ()=>{
    document.body.style.backgroundColor = 'yellow';
});
green.addEventListener('click', ()=>{
    document.body.style.backgroundColor = 'green';
});