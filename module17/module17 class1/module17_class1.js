
//Object
let car = {
    brand:"toyota",
    model:"axio",
    year:"1988",
    features:["ac","abs","bluetooth"],
    start: function(){
        console.log("car started")
    }
}

console.log(car.brand)
console.log(car.features)
console.log(car.features[2])

//is a function
car.start()

//JSON

let car_json ={"brand":"toyota","model":"axio","year":"1988","features":["ac","abs","bluetooth"]}
console.log(car_json)

// Object to json
let car_json_result = JSON.stringify(car)

console.log(car_json_result)

// JSON to Object 2 step (string convert then object convert)
let car_json_string =JSON.stringify(car_json)


let car_object=JSON.parse(car_json_string)

// Array
let fruits = ["apple","orange","mango","banana"]
console.log(fruits[2])
console.log(fruits.length)

// add 1 element fruits in last
fruits.push("watermeloon")
console.log(fruits)

//last element delete
fruits.pop()
console.log(fruits)

// add 1 element fruits in first
fruits.unshift("cherry")
console.log(fruits)

// array full one by one print using loop
for (let i=0; i<=fruits.length; i++){
    console.log(fruits[i])
}

// array full one by one print using forEach
fruits.forEach(function(item){
    console.log(item)
});

// all element in uppercase in a list
let fruits_uppercase = fruits.map(function(item){
     return item.toUpperCase();
});
console.log(fruits_uppercase)

// array sort 
let sorted_fruit = fruits.sort()
console.log(sorted_fruit)

//array reverse
let reversed_fruit = fruits.reverse()
console.log(reversed_fruit)

//string

let fname = "Abdullah"
let lname = "Ahnaf"

console.log(`My full name is ${fname} ${lname}`)

//Any value in a string
console.log(fname[2])

//length of a string
console.log(fname.length)

// space remove in a string
let bike = "   Apachi 4v   " 
console.log(bike)
//start and end trim
console.log(bike.trim())
//start trim
console.log(bike.trimStart())

//End trim
console.log(bike.trimEnd())

// upper and lower
console.log(fname.toUpperCase())
console.log(fname.toLowerCase())

//replace
let full_name = fname.replace("Abdullah","Ahnaf Shahriar")
console.log(full_name)

// date and time

let date = new Date();
console.log(date)
console.log(date.getFullYear())
console.log(date.getHours())
console.log(date.getMonth())
console.log(date.getTime())

// Math 
console.log(Math.PI)

// 
let price = 455.7;
let price_round = Math.round(price)
console.log(price_round)
//always .value minus
console.log(Math.floor(price))
//random number
let number = Math.random()*100
console.log(number)

console.log(window.innerHeight)
console.log(window.innerWidth)
console.log(window.location)
console.log(window.document.title)

// window
window.alert("logged in successfully")
window.confirm("do you want to stay in this website")
window.prompt("Inter your name here")
//window.open("https://www.youtube.com/")
setInterval(() => 
document.write("hello welcome to my website <br>"),5000
);

console.log(navigator.appName);
console.log(navigator.userAgent);
console.log(navigator.appVersion);
// core 
console.log(navigator.hardwareConcurrency);

console.log(navigator.credentials);






