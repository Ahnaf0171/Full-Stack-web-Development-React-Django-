document.write("<br> hello i am external link")

console.log("hello i am console log")

var name= "ahnaf";

let age1 = 27

const PI = 3.12;

document.write("<br>")

document.write(PI)

document.write("<br>")

document.write(age1)

// var and let difference
//var function scope
function name1(){
    var fname ="Abdullah";
    //block
    if(true){
         var fname="Ahnaf";
        console.log(fname)
    }
    console.log(fname)

}
name1 ();

//let block scope
function name2(){
    let lname ="Abdullah";
    //block
    if(true){
        let lname="Ahnaf";
        console.log(lname)
    }
    console.log(lname)

}
name2 ();

let employee = {nameof:"ahnaf", age: 27, position:"software engineer"}

document.write("<br>" + typeof age)
document.write("<br>" + typeof employee)
document.write("<br>" + typeof nameof+"<br>")

let weather ="dfjhkg"
 switch(weather){
    case "sunny":
        document.write("today is sunny day")
    break;
    case "hot":
        document.write("today is a very hot day")
    break;
    case "cold":
        document.write("today is a very cold day")
    break;
    default: 
        document.write("Invalid input")
 }
//for loop
 let count =1;
 for (count; count<=10; count++){
    document.write("<br> for loop"+ count)
 }

 //while loop

 let count1 = 5;

 while(count1<=10){
    document.write("<br>while loop"+count1)
    count1++;
 }
//do while loop

let count3= 10;
do{
    document.write("<br> do while loop"+count3+"<br>")
    count3++;
}while(count3<=20);
 
document.write("<br>")
// for in loop

student = {
    name : " ahnaf",
    age: 27,
    institutions: "EWU",
    graduated: true,
    gpa : 3.08,
}
 for (i in student){
    document.write(i+" : "+student[i]+"<br>")
 }

 //write a program where the input is 5 the output should be 5*4*3*2*1 = 120
 let input = 5;
 let result1 =1;
 for(input; input >=1; input--){
    result1 =result1*input; 
   
 }
 document.write("<br>"+result1)

