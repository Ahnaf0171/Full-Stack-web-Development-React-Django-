'''
### normal  function 

def hello():
    print("hello world")

hello()

## default parametr
def add(a,b,c= 10):
    sum = a+b+c
    print(sum)
add(12,44)

###### unlimited perameter

def minus(*num):
    print(num)
minus('ahnaf',1,7,3,4,)

###### sum of a tuple 
def tuple(*num):
    sum = 0
    for i in num:
        sum = sum + i
        print(i)
    print(sum)
tuple(1,1,7,3,4,)


#### dictionary with funtion 

def employee(**person):
    print(person.keys())
    print(person['name'])

employee(
    name= "abdullah ahnaf",
    age =  26,
    city =  "Dhaka",
    salary = 25000,
)
##### dictonary print using function and loop
def all(**p):
    for i,j in p.items():
        print(i,":",j)
    
all(
    name= "alif",
    age =  16,
    city =  "ctg",
    salary = 1000,
)

######## function return multiple values 

def cal(a,b):
    sum = a+b
    div= a/b
    sub = a-b
    mul =a*b
    return sum, sub,mul,div 

result = cal(10,20)
print(result)

######## function-list  early return

def even_n(num):
    for i in num:
        if i % 2 == 0:
            return i 
    return None

res = even_n([1,2,3,4,5,6,7,8,7,95,6,5,7,3,2,2,1])
print(res)

##### lambda function (anonymous), no need to reuse, small task, readibility 

ans = lambda: 2+4
print(ans())

ans = lambda x,y : x+y
print(ans(30,40))

###### local function 

def addition():
    x = 20   ######### local
    y= 30
    print(x+y)
addition()

###### global function 
x = 100  ######### global
y= 30
def addition():
    print(x+y)
addition()

#########from  local change global 

x= 100

def add1():
    global x 
    x = 200
    print(x+10)
add1()

def add2():
    print(x+20)
add2()

######## file create, write 
with open("ahnaf.text","w") as file :
    print("created")
    file.write("hello ahnaf")
######## file read, write 
with open ("ahnaf.text","r") as file: 
     content = file.read()
     print(content)

##### file rename

import os

# os.rename("ahnaf.text","abdullah.text")

######## zip file create 

import zipfile

with zipfile.ZipFile("some text file.zip", "w") as zip:
    zip.write("abdullah.text")
    zip.write("ahnaf.text")

with zipfile .ZipFile("some text file.zip", "r") as zip:
    zip.extractall()
    extrctd_file =zip.namelist()
    print(extrctd_file)

###### CSV file create
employee_data= [
    ["name", "id", "age", "salary" ],
    ["alif", "01", "24", "20000" ],
    ["shorif", "02", "27", "10000" ],
    ["abir", "03", "27", "25000" ],
    ["ahnaf", "04", "26", "20000" ],
] 
import csv

with open ("employee.csv", "w") as file:
    employee = csv.writer(file)
    employee.writerows(employee_data)
    print("successfully created CSV")

###### CSV file read

with open("employee.csv", "r") as file:
    employee = csv.reader(file)
    for i in employee:
        print(i)

####### single exception 

try:
    div = 10/0
    print(div)
except:
    print("error for division")

####### multiple exception 
try:
    with open("ahnaf.text", "r") as file:
        file2 = file.read() 
        result = 10/int(file2)
except FileNotFoundError :
    print("file not found")
except ValueError :
    print("value error")

###### OR mode convenient

try:
    with open("ahnaf.text", "r") as file:
        file2 = file.read() 
        result = 10/int(file2)
except Exception as e:
    print(e)
finally :
    print("successfully completed the code ")

'''

###### linear search 
#this is buitin max fucnction  
n1 = [6,2,3,4,5,6,23,45,3,52,3,98,99]
n1_max = max(n1)
print(n1_max)

######## write a code where in a list mmax number 

import random 

number =[]
for i in range(1,11):
    number.append(random.randint(1,100))
print(number)
value = float('-inf')
for x in number:
    if x > value:
        value = x
print(value)

##### library  
import datetime

time = datetime.datetime.now()
print(time)