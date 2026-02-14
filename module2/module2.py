

# logic pass or fail


n = input("number : ")
m = int(n)

if m >= 80:
    print("A+")
elif m >= 70:
    print("A")
elif m >= 70:
    print("b")
elif m >= 60:
    print("c")
elif m >= 50:
    print("d")
else :
    print("fail")


# Nested if else positive or negative and even or odd number check 

o = input("number : ")
p = int(o)

if p > 0 :
    if p%2 == 0 : 
        print(p,"positive and even ")
    else : 
         print(p,"positive and odd ")
else :
    if p%2 == 0 : 
        print(p,"netive and even ")
    else : 
        print(p,"netive and odd ")

# leap-year or not 1900 is not leap year 
 
yr = input("Year: ")
yr = int(yr)

if yr%4 == 0:
    if yr% 100 == 0:
        if yr% 400 ==0:
             print(yr,"leap year")
        else :
             print(yr,"not leap year")
    else :       
        print(yr," leap year")
else :
    print(yr," not leap year")
   

### list 

fruits = ["apple", "banana", "orange"]
print(fruits) 
fruits.append("lichi")
print(fruits[3]) 
print(len(fruits)) 
for i in fruits:
    print(i)
for i in range(4):
    print(i)
fruits.pop()
print(fruits) 
"apple" in fruits

# function 

def add(a,b):
    c = a + b 
    print(c)
add(5,7)


def multiply(a,b):
    c = a * b 
    return c
multiplication =  multiply(5,7)
print(multiplication)


def hello(n):
    print("hello", n)

name =input()
result = hello(name)
print(result)

# for loop

def namata(n):
    for i in range(1, 11):
        print(n,"*", i, "=", n*i)
namata(4)

### string 
x1 = "python django course"
x2 = "i joined the course "
print(x1+". "+x2)
x3 =f"{x1} {x2} !" 
print(x3)
a = '''
my name is ahnaf
i am a gratuated person 
i completed my graduation from "East West University"
'''
print(a)

x1 = "python django course"
print(x1[0:6])
print(x1[0::2])

n1 = "10"
n2 = "20"
print(n1 +n2)
print(n1 * 4)

s1 = "my name is Abdullah Ahnaf"
s2 = s1.split(" ")
for i in s2:
    print(i)

# concat 
n1 = "Bangladest"
n2 = "is"
n3  = "beautiful"
print(n1+n2+n3)
result ="{} {} {}!".format(n1,n2,n3) 
print(result)
x = "My name is Abdullah ahnaf"
y = x.split(" ")
print(y)
z = ['My', 'name', 'is', 'Abdullah', 'ahnaf']
r = " ".join(z)
print(r)
a1 = "  bangladesh is a very beautiful country  " 
a2 = a1.strip()
a3 =a1.lstrip()
a4 =a1.rstrip()
print(a2)
print(a3)
print(a4)
a3 = "Bangladesh"
for i in a3:
    print(i)
print(len(n1))
print(n1[0:3])
print(n1[3])
n4=n1.upper()
print(n4)
print(n1.capitalize())
print(n1.split())

numbers ="127654763"
r1 = numbers.isdigit()
print(r1)
text ="my name is ahnaf9823"
r2= text.isalpha() 
print(r2)

### while loop



### dict
person ={
    'name': 'Abdullah Ahnaf',
    'age': 25, 
    'bangladeshi': True
}
print(person)
print(person['name'])

### set 

#mutable 
unique_number ={1,2,3,4,5,5,5,5}
print(unique_number)

# immutable
unique_number =frozenset([1,2,3,4,5,5,5,5])
print(unique_number)


######## try catch

try :
    a = "Ahnaf"
    b = int(a)
    print(b)

except Exception as e:
    print(e)


#### math library 
import math 
print(math.sqrt(4))
print(math.pow(2,4))
print(math.gcd(12,4))
print(math.lcm(12,4))



