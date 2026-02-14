### CLASS AND METHOD

class Cal:
    a = 9
    b = 1
    c = 20
    sum = a+b+c

    def add(self):
        sum2 = self.a + self. b
        total_sum =self. sum
        print(sum2)
        print(total_sum)
    
    def multiply(self, x, y):
        sum = self.sum 
        total = sum * x * y
        print(total)
    
    def multiple_method(self):
        self.multiply(5,3)

obj1 = Cal()
print(obj1.a)

obj2 = Cal()

obj2.add()
obj2.multiply(5,5)
obj2.multiple_method()

######## CONSTRUCTOR METHOD
### autometic execution and cannot return 

class Constructor:
    x = 10 #x = 50                     ### class variable
    y = 20
    #z = 300
    def __init__(self, a, b, zvalue, xvalue):   ### constructor method (autometic execution and cannot return )
        self.z = zvalue #### instance variable
        self.x = xvalue  ######### class variable x value updrade
              
        sum = self.x + self.y + a + b
        print(sum)
    def addtwo(self):
        print(self.x + self.y + self.z)

object1 = Constructor(100,200, 300, 50)    ### (a =100, b= 200 zvalue = 300, xvalue= 50)
print(object1.x)  
object1.addtwo()
print(object1.z)

######### static method reason : without creating an oject 

class Mystatic:

    x= 10
    y =20

    @staticmethod                       ###### static method
    def add():
        print(Mystatic.x + Mystatic.y)
    
Mystatic.add()          ###### we can call a class without an object
print(Mystatic.x)        ### it is al class variable and also static variable 

object2 = Mystatic()
print(object2.y)
print(object2.add())

######## inharitance
#### single inharitance
class Father:
    a = 200
    b = 100
    def add(self):
        print(self.a+self.b)

class Son(Father):
    pass
person = Son() 
print(person.a)
print(person.b)
person.add()

#### multiple inharitance

class Father:
    a = 200
    b = 100
    def add(self):
        print(self.a+self.b)

class Mother:
    x = 600
    y = 200
    def sub(self):
        print(self.x-self.y)

class Son(Father,Mother):
    pass

person = Son() 
print(person.x)
print(person.y)
person.sub()

####### Multilevel Inheritance

class grandFather:
    a = 1000
    b = 200
    def mul(self):
        print(self.a*self.b)

class Father(grandFather):
    x = 600
    y = 200
    def div(self):
        print(self.x/self.y)

class Son(Father):
    pass

person = Son()
print(person.x) 
print(person.y)
print(person.a)
print(person.b)
person.mul()

###### Constructor with inharitance

class Father:
    a = 200
    b = 100
    def add(self):
        print(self.a+self.b)
    def __init__(self):
        print("Father  costructor")

class Son(Father):
    pass
person1 = Son()
person2 = Father() 

####### 2 class contructor
class Father:
    a = 200
    b = 100
    def add(self):
        print(self.a+self.b)
    def __init__(self):
        print("Father  costructor")

class Son(Father):
    def __init__(self):
        print("son constructor")
person1 = Son()
person2 = Father() 

print("father constructor using son")

class Father:
    a = 200
    b = 100
    def add(self):
        print(self.a+self.b)
    def __init__(self):
        print("Father  costructor")

class Son(Father):
    def __init__(self):
        super().__init__()
        print("son constructor")
person1 = Son()

######### static with enharitance 

class Sofiq:
    c = 1000000
    d = 2500000
    @staticmethod
    def own():
        print(Sofiq.c + Sofiq.d)
        return Sofiq.c + Sofiq.d
        

class Shorif(Sofiq):
    csh = 2000000
    def total(self):
        own = self.own()
        sum = self.csh + self.c + own
        own
        print(sum)
        
Sofiq.own()
Shorif.own()
print(" full code ")

person_total_own = Shorif()

person_total_own.total()

######## overriding

class Father:
    a = 200
    b = 100
    def add(self):
        print(self.a+self.b)

class Son(Father):
    def add(self):
        print(self.a + self.b + 50)

obj4 = Father()
obj4.add()
obj5 = Son()
obj5.add()

###### abstruction in python 
from abc import ABC,abstractmethod
class Nana(ABC):
    @abstractmethod
    def eleven20(self):
        pass
    
    
    def one10(self):
        for i in range(1,11):
            print(i)

class Baba(Nana):
    def eleven20(self):
        for i in range(11,21):
            print(i)

number = Baba()
number.eleven20()
number.one10()

####overloading

class Overloading:
    a = 100
    b = 20
    def add(self, x = 0, y = 0):
        print(self.a + self.b + x + y)

    def multiply(self,*x):
        print(x)
        
sum1 = Overloading() 
sum1.add()
sum1.add(80)
sum1.add(80,200)
sum1.multiply(80,200)
sum1.multiply(80,200,500,1000,350)

###modifiers
### pulic modifiers inside class, outside class and childclass accessable

class Car:

    brand = " Toyota"

    def name(self):
        print(f"The car brand is {self.brand}")

class Car2(Car):
    def name2(self):
        print(f"The car brand is {self.brand}")
obj = Car()
obj.name()
print(obj.brand)
obj2 = Car2()
obj2.name2()

####### protected modifier inside class and childclass accessable outside class accecable but give warning

class Car:

    _brand = " Toyota"

    def name(self):
        print(f"The car brand is {self._brand}")

class Car2(Car):
    def name2(self):
        print(f"The car brand is {self._brand}")
obj = Car()
obj.name()
print(obj._brand)
obj2 = Car2()
obj2.name2()

####### private modifier inside class accessable childclass and outside class  not accecable 

class Car:

    __brand = " Toyota"

    def name(self):
        print(f"The car brand is {self.__brand}")

class Car2(Car):
    def name2(self):
        print(f"The car brand is {self.__brand}")
obj = Car()
obj.name()
#print(obj.__brand)
obj2 = Car2()
#obj2.name2()

####### Getter and setter method for private variable 

class Car:
    __brand = "Mazda"
    
    @property                             #### Getter Method
    def brand(self):
        return self.__brand
    
    @brand.setter
    def brand(self, value):
        self.__brand = value
        

car_nm = Car()
#print(car_nm.__brand) because private variable 
print(car_nm.brand)
car_nm.brand="Allion"
print(car_nm.brand)

###### Encapsulation

class Bankacc:
    __balance = 0

    def deposit(self,amount):
        if amount > 0 :
            self.__balance = self.__balance + amount
            print("deposit success")
        else:
            print("invalid Input")
    def withdraw(self,amount):
        if amount >0 and amount<= self.__balance:
            self.__balance = self.__balance - amount
            print("withdrow success")
    def checkblanace(self):
        return self.__balance
    
ahnaf = Bankacc()
ahnaf.deposit(100)
ahnaf.withdraw(40)
print(ahnaf.checkblanace())


##################### Live class ##########################################

###### normal class and method

import math
class Fraction:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
        print(f"this is init method {num1} and {num2}")

    def __str__(self):
        return f"this is str method {self.num1} and {self.num2}"
    
    def simplify(self):
        g = math.gcd(self.num1,self.num2)
        ##print(g) vlaue: 20
        self.num1 = self.num1//g
        self.num2 = self.num2//g
    
    def add(self, f):
        new1 = math.lcm(self.num2, f.num2) #40
        new2 = 30
        return Fraction(new1, new2)


frctn1 = Fraction(20,40)
frctn2 = Fraction(10,40) 
print(frctn1)
frctn1.simplify()
print(frctn1)
frctn3 = frctn1.add(frctn2)
print(frctn3)


######## add 2 object using a method

class Addition:

    def __init__(self, n1, n2):
        self.n1 = n1
        self.n2 = n2
        
    def __str__(self):
        return f"{self.n1} + {self.n2} = total {self.n1+ self.n2}"

    def __add__(self, o):
        n1 = 400#self.n1 + o.n1
        n2 = 600#self.n2 + o.n2
        return Addition(n1,n2) 

ad1 = Addition(100,200)
ad2 = Addition(300,400)
total_add = ad1 + ad2
print(total_add)
print(dir(total_add))

import datetime
time = datetime.datetime.now()
print(time)

##### function using many arguments 
def ahnaf6(*a):
    sum = 0
    for i in a:
        sum = sum +i
    print(sum)

ahnaf6(10,20,30,40)