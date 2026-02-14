console.log("hello console")
//function
function add(num1, num2){
    console.log(num1+num2)
}
add(20,30);
//function with $
function sub(num3, num4){
    subtract = num3-num4
    console.log(` this is the sub of ${num3} - ${num4} and the value is ${subtract}`)
}
sub(100,30);
// fuction with return 
function mul(num5, num6){
    multiply = num5*num6;
    return multiply
}
 multiplication = mul(7,9);
 console.log(`total multiplication value is ${multiplication}`)
//function with function
function divide(num7, num8){
    division = num7/num8;
    console.log(division)
}
divide(multiplication,5)

// function without name
 adding = function (num9, num10){
    return num9 +num10;
 }
console.log(adding(40,90));

//arrow fuction
let addarrow = (num12,num13) => num12+num13;
console.log(addarrow(600,300));


//auto fuction call without call

(function myname(){
    console.log("My name is Ahnaf")
 })();

 //auto fuction call and destroy

 const appconfig = (function(){
    apikey = "12345";
    return apikey;
 })();
 console.log(appconfig)

 // normal function 

 function normal(){
    console.log("first value")
    console.log("second value")
    console.log("third value")
    console.log("fourth value")
 }
 normal();

// Generetor functioin
function* generetor(){
    yield "first generetor value";
    yield "second generetor value";
    yield "third generetor value";
    yield "fourth generetor value";
}
const gen = generetor();
console.log(gen.next());
console.log(gen.next());
console.log(gen.next());
console.log(gen.next());
console.log(gen.next());

// recursive function

function fec(n){
    if(n==0){
        return 1;
    }
    return n*(fec(n-1))
}
let factorial = fec(5);
console.log(factorial)

// normal function with factorial

function factorialwithloop(x){
    let result =1;
    for(let i=1; i <= x; i++){
        result = result * i;
      
       
    }
    console.log(result)
}
factorialwithloop(7);
