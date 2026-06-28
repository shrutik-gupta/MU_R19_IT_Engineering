arr = [1,2,3,4];
function arrIterator (arr){
    let index = 0;
    return{
        next :  function (){
                    if(index < arr.length){
                        return {value : arr[index++] , done : false}
                    }
                    else{
                        return {done : true}
                    }
                }
    }
}
const iterator = arrIterator(arr)
console.log(iterator.next());
console.log(iterator.next());
console.log(iterator.next());
console.log(iterator.next());
console.log(iterator.next());

function* generator (){
    yield 1;
    yield 2;
    yield 3;
}
const gen = generator();
console.log(gen.next())
console.log(gen.next())
console.log(gen.next())
console.log(gen.next())