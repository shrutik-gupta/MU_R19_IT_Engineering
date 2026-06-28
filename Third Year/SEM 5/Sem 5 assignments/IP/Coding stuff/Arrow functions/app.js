const output = document.getElementById("output");
const factans = document.getElementById("factans");
const factnum = document.getElementById("factnum");
const fibans = document.getElementById("fibans");
const fibnum = document.getElementById("fibnum");

const factorial = (a)=>{
    if (a==0 || a==1){
        return 1;
    }
    else{
        return a * factorial(a-1);
    }
}

const fibonacci = (a)=>{
    if(a==0 ){
        return 0;
    }
    else if(a==1){
        return 1;
    }
    else{
        return fibonacci(a-1) + fibonacci(a-2);
    }
}

const fibseries = (a)=>{
    let series = [0,1]
    if(a==0){
        return [0];
    }
    if(a==1){
        return [0,1];
    }
    else{
        for (let i = 2 ; i<=a; i++){
            let tempans = series[i-1] + series[i-2]
            series.push(tempans)
        }
        return series;
    }
}

factans.addEventListener("click",()=>{
    let a = factnum.value
    let answer = factorial(a);
    output.innerHTML = answer;
})

fibans.addEventListener("click", ()=>{
    let a = fibnum.value
    let answer1 = fibonacci(a)
    let answer2 = fibseries(a)
    output.innerHTML = `Fibonacci number: ${answer1} <br> Fibonacci series: ${answer2}`;
})
