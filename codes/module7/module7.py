''' Key function in json
1. json.dumps() (convert dictionary or object to json string)
2. json.loads() (converting json string to python object)

3. json.dump() (PYTHON OBJECT K  AKTA json file er moddhe write kre )
4. json.load() (json string er kono file k read krte chaile )

'''
### python object or dictionary --------> json string

import json

person1= {
    "name":"Ahnaf",
    "age":"26",
    "city":"dhaka",
    "hasChildren":"false",
    "tilte":"[data analyst, web developer]",
}
person1_json =json.dumps(person1, indent= 4)
print(person1_json)


### json string --------> python object or dictionary 

import json

person2_jon= '{"name":"Ahnaf","age":"26","city":"dhaka","hasChildren":"false","tilte":"[data analyst, web developer]"}'
person2 =json.loads(person2_jon)
print(person2.keys())

### python object or dictionary --------> json string ++ and write in a file 

person3= {
    "name":"Ahnaf",
    "age":"26",
    "city":"dhaka",
    "hasChildren":"false",
    "tilte":"[data analyst, web developer]",
}

with open("person.json", "w") as jsonpersonfile:
    json.dump(person3, jsonpersonfile, indent = 4)

### json file read and motdify to  --------> python object or dictionary

with open("person.json", "r") as personobject:
     personobj = json.load(personobject)
     print(personobj.values())

###### Date-time

import datetime 
time = datetime.datetime.now()
time_date = time.date()
time_month = time.month
time_day = time.day
time_hour = time.hour
time_minute = time.minute

print(time) 
print(time_date) 
print(time_month) 
print(time_day) 
print(time_hour) 
print(time_minute) 
 
### Age calculation

birth_date = datetime.datetime(1998, 12, 27)
todays_date = datetime.datetime(2024, 12, 12)
age = todays_date - birth_date
print(age)

fifteendaysago_date = todays_date - datetime.timedelta(days=15)
print(fifteendaysago_date )


#########  module ( i created a module name calulator )

from calculator import x, y, add, sub, mul, div, Test

print(add(10, 20))
print(sub(30, 10))
print(mul(5, 4))
print(div(40, 8))
print(x)
obj = Test()
print(obj)
#### Buildin module 

import math

root4 = math.sqrt(16)
print(root4)

import os

r = os.getcwd() ### get current w directory
print(r)

import datetime

today_time = datetime.datetime.now() 
print(today_time)

import sys

version_python = sys.version
print(version_python)


import random 

random_number = random.randint(1,100)
print(random_number)

import time 

time_now = time.time()
print(time_now)

import json
#pthon to json
shorif_detail = { "name":"shorif",
                    "job":"police" }
shorifjson = json.dumps(shorif_detail, indent=4)
print(shorifjson)

# json to python 
shorif_object = json.loads(shorifjson)
print(shorif_object.keys())

# python to jsonfile + file write
abir_detail = { "name":"Abir",
                    "job":"civil Engineer" }

with open ("abir.json","w") as abirfile:
    json.dump(abir_detail,abirfile)

with open ("abir.json", "r") as abirjson:
     r = json.load(abirjson)
     print(r.keys())
    


##### hhtp module

import http.client

# Provide a valid host for the HTTPS connection
conn = http.client.HTTPSConnection("www.example.com")

# Make a GET request to the root path
conn.request("GET", "/")

# Get the response
response = conn.getresponse()

# Print the status code of the response
print(response.status)

# Close the connection
conn.close()

#### hash module 

import hashlib

password = b"alif"
pass_hash = hashlib.md5(password)
print(pass_hash.hexdigest())

### CSV file 

import csv

with open ("ahnaf.csv", "w") as file:
     writer = csv.writer(file)
     writer.writerow(["name","ahnaf"])
     writer.writerow(["name","abir"])


### package create or multi level module create name (ostad)
import ostad

print(ostad.add(10,20))
print(ostad.sub(10,20))
print(ostad.mul(10,20))
print(ostad.div(10,20))

''' some package = a framework '''

####### matplotlib package

'''
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

plt.plot(x, y)  # Plot x and y values
plt.title("Simple Line Plot")  # Add a title
plt.xlabel("X-axis")  # Label the X-axis
plt.ylabel("Y-axis")  # Label the Y-axis
plt.grid(True)  # Add grid lines
plt.show()  # Display the plot

'''
####### Requests package 
import requests

url = "http://api.open-notify.org/astros.json" ### API
response = requests.get(url)

if response.status_code == 200:
    print("success")
    python_dic = response.json()
    print(python_dic)
else:
     print("not found")
### python_dic is the dictionary name 
value = python_dic['people']
total_iss = 0
total_tiangong = 0
for i in value:
    
    print(f"{i['name']} is in the {i['craft']}")
    if i['craft'] == 'ISS':
        total_iss =total_iss+1
    else: 
        total_tiangong = total_tiangong+1
print(f"total ISS: {total_iss} total tiangong: {total_tiangong}")

import os 

print(os.getcwd())

############import re (regular expression must learn) ########################

#### 3 tire architecture = client---> server ---> database 
# ( data interchange using json client ---> server)


### from an api read the data

import requests

url2 = 'http://164.68.107.70:6060/api/v1/ReadProduct'
response = requests.get(url2)
response2 = response.json()
print(response.status_code)
print(response2)

import requests

# API Endpoint
url3 = 'http://164.68.107.70:6060/api/v1/CreateProduct'

# Payload for the POST request
payload = {
    "ProductName": "ahnafproductnew5",
    "ProductCode": "2017"
}

# Headers for the request
headers = {"Content-Type": "application/json"}


response3 = requests.post(url3, json=payload, headers=headers)
result = response3.json()  
print("Response JSON:", result)
    
    
   
header3 = response3.headers
print("Response Headers:", header3)

### install postman and create a work space 







