
# if else condition
a = 40
b = 50
c = a != b
print(c)

#a= input("Day:")
#b= input ("today is a public holiday :")
#c= input ("today are y sick  :")

a = "sunday"
if a == 'saturday' or a == 'sunday' or b=='yes' or c =='yes ' :
    print("offday")
else:
    print("today i have to go to office ")


#marks = input()
#marks =int(marks)
marks = 77  
if marks <= 100 and marks >= 80:
    print("A+")
elif marks < 80 and marks >= 70:
    print("A")
elif marks < 70 and marks >= 60:
    print("B")
elif marks < 60 and marks >= 50:
    print("c")
else: 
    print("fail")

#### loop
###list
fruits = ["apple", "banana", "orange", "cherry" ]

for i in fruits:
    print(i)

### string
word = "bangladesh"
for i in word:
    print(i)

##### numbers

for i in range(1, 11):
    print(i)

### OR
num = range(1,6)
for i in num:
    print(i)

##### dictionary loop
exam_marks = {'phy':65, 'che': 87, 'bio':90, 'eng':66}
for sub,mrks in exam_marks.items():
    print("{} : {}".format(sub,mrks))

###### set in loop
set1 = {1,2,3,4,3,4,"ty","py"}
for i in set1:
    print(i) 

####### loop in break and continue

for i in range(1,11):
    if i==7:
        break
    print(i)

for i in range(1,11):
    if i==5:
        continue
    print(i)

### while loop
fruits = ["apple", "banana", "orange", "cherry" ]

index = 0
while index < len(fruits):
    print(fruits[index])
    index = index+1

### string using while loop
indx =0 
word = "lieyoutenant"
while indx < len(word):
    print(word[indx]) 
    indx = indx +1

### break in while loop
strt =0 
end = 11
while strt <= end:
    if strt ==5:
        break
    print(strt)
    strt =strt+1

### continue in while loop
strt =0 
end = 11
while strt <= end:
    if strt ==8:
        strt =strt+1
        continue
    print(strt)
    strt =strt+1

#### list 

fruits = ["apple", "banana", "orange"]
fruits.append("lichi")
print(fruits)
print(fruits[3])
print(fruits[1:3])
fruits.insert(2,"watermelon")
print(fruits)
fruits2 =["mango","cherry", "olive"]
fruits.extend(fruits2)
print(fruits)
fruits.pop()
print(fruits)
count_element = fruits.count("cherry")
print(count_element)
fruits.sort()
print(fruits)
num=[1,3,4,5,6,7,5,5,4,3,2]
num.sort()
print(num)
num.reverse()
print(num)

####### tuple 

fruits = ("apple", "banana", "orange", "apple", 1,2,3,4)
print(fruits[1])
print(fruits)
for i in fruits:
    print(i)
fruits =list(fruits) ######## convert tuples into list
###########size fixed cannot extend####

######
fruits = {"apple", "banana", "orange", "apple", 1,2,3,4}
#### no index in sets
print(fruits)
fruits.add(9)
print(fruits)
fruits.update(["lichi"])
print(fruits)
fruits.remove("apple")
print(fruits)

set1 ={1,2,3,4,3,4,5}
set2 ={1,4,5,5,6,6,7,}
set1.union(set2)
print(set1)

##### Dictionary 

person ={
    'name':"abdullah ahnaf",
    'age' : 26,
    'city': "Dhaka",
    'salary' : 25000,
}
######dictionary is  unordered 
print(person)
person.update({"age": 27})
print(person)
print(person.keys())
print(person.values())
print(person.items())
age = person.pop("age")
print(age)
print(person)
print(person.get('name'))
'''
##############Function 
"""a man wants to buy a  car bdgt =20000, clrslvr,red,yellow brand= totota maximum milagwe 30000
if the milage is 30000 - 40000 budget 10000  

def buy_car(b, c, br, milage):
    budget = 20000
    color = ["red", "yollow", "white"]
    brand = "toyota"
    milage = 30000
    if (b <= budget and c in color and br == brand and milage <= 30000) or (b <= budget//2 and c in color and br == brand and  30000 < milage >= 40000):
        print("i will buy")
    else :
        print("i can't buy")






b1 = input("Budget:") 
b1 = int(b1)
c1 = input("Color: ")
br1= input("Brand: ")
m1 = input("Milage:") 
m1 = int(m1)

buy_car(b1,c1,br1,m1)

"""

#### for loop 

#####1,2,3,4,5,6,..100 total sum
'''
sum = 0
for i in range(1,101):
    sum = sum + i

print(sum)

#####1,5,9,14,..100 sum of all

sum1 = 0

for i in range(1,20, 4):
    sum1 = sum1 + i
    print(i, sum1)
print(sum1)


########### while loop 

#####1,2,3,4,5,6,..100 total sum

sum2 = 0 
i = 1
while i <= 100:
    i = i+1
    sum2 = sum2 + i

print(sum2)

#####1,5,9,14, ..100 total sum

sum3 = 0 
i = 1
while i <= 100:
    i = i+4
    sum3 = sum3 + i
    print(i, sum3)

print(sum3)



######## i give a number 10 the output will be 25

def add(n):
    sum = 0
    for i in range(1, n+1):
        sum = sum +i 
    return sum

n = input("Number: ")
n = int(n) 
while n != 0:
    r = add(n)
    print(r)
    n = input("Number: ")
    n = int(n) 

######## i give a number 10 the output will be 25 whil while and for loop 

num = input("Number: ")
num = int(num)

while num != 0:
    sum= 0 
    for i in range(1, num+1):
        sum = sum + i
    print(sum)
    num = input("Number: ")
    num = int(num)


######## JSON every language know it 
###### object to json
import json
person = {                                                #### person is a obejct and a dictionary
    "name":"Abdullah Ahnaf",
    "age": 25,
    "salary": 25500,
    "address": "144th north goran",
    "Bangladeshi": True
} 
####JSON is a string
person_json = json.dumps(person, indent=4)                    #### person_json is a string 
print(person_json)

########## json to object
person1_json = '{"name": "Abdullah Ahnaf", "age": 25, "salary": 25500, "address": "144th north goran"}'

person_object = json.loads(person1_json)
print(person_object.keys())

#########python list to JSON array
people = [
    {"name":"Abdullah Ahnaf", "age": 25, "salary": 25500,},
    {"name":"shorif", "age": 27, "salary": 30000,},
    {"name":"Abir", "age": 26, "salary": 2000,},
    {"name":"rana ", "age": 29, "salary": 50000,},
] 

people_json = json.dumps(people, indent=4)
print(people_json)

######json array to python list 

{
    "name": "Abdullah Ahnaf",
    "age": 25,
    "salary": 25500,
    "address": "144th north goran",
}


people_json1= [
    {
        "name": "Abdullah Ahnaf",
        "age": 25,
        "salary": 25500
    },
    {
        "name": "shorif",
        "age": 27,
        "salary": 30000
    },
    {
        "name": "Abir",
        "age": 26,
        "salary": 2000
    },
    {
        "name": "rana ",
        "age": 29,
        "salary": 50000
    }
]