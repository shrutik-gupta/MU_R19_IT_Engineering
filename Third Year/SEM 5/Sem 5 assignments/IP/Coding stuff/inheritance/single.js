class Animal{
    constructor(name){
        this.name = name;
    }
    speak(){
        console.log(`${this.name} speaks`)
    }
}

class Dog extends Animal{
    constructor(name, breed){
        super(name);
        this.breed = breed;
    }
    country(){
        console.log(`${this.name} who is a ${this.breed} breed is from india`)
    }
}

let obj = new Dog("Sheru" , "Rot viler")
obj.country();
obj.speak();