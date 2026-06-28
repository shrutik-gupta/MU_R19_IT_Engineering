function* numberGenerator() {
    console.log("Generator started");
    yield 1;  
    yield 2;  
    yield 3;  
    console.log("Generator ended");
}
const gen = numberGenerator();
console.log(gen.next().value);  
console.log(gen.next().value);  
console.log(gen.next().value);  
console.log(gen.next().value);  
function* infiniteGenerator() {
    let i = 1;
    while (true) {
        yield i++;
    }
}
const infiniteGen = infiniteGenerator();
console.log(infiniteGen.next().value);  
console.log(infiniteGen.next().value);  
console.log(infiniteGen.next().value);  
console.log(infiniteGen.next().value);  
