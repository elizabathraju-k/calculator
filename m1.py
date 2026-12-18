'''import json
x={
    "name":"John",
    "age":30,
    "married":True,
    "divorced":False,
    "children":("Ann","Billy"),
    "pets":None,
    "cars":[
        {"model":"BMW 230","mpg":27.5},
        {"model":"Ford Edge","mpg":24.1}
    ]
}
print(json.dumps(x))

import json
x='{"name":"John","age":30,"city":"New York"}'
y=json.loads(x)
print(y)
print(y["age"])

import json
x={
    "name":"John",
    "age":30,
    "city":"New York"
}
y=json.dumps(x)
print(y)

import json
print(json.dumps({"name":"John","age":30}))
print(json.dumps(["apple","bananas"]))
print(json.dumps(("apple","bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(True))
print(json.dumps(False))

import math
number=math.pow(10,2)
print("The power of number : ",number)

import math
number=math.floor(10.25201)
print("The Floor value is : ",number)

import math
number=math.ceil(10.25201)
print("The ceil value is : ",number)

import math
number=math.factorial(7)
print("The factorial of number : ",number)

import math
number=math.modf(44.5)
print("The modf of number : ",number)

import math
x=math.sqrt(64)
print(x)

import math
x=math.pi
print(x)

import random
list1=[1,2,3,4,5,6]
print(random.choice(list1))

import random
r1=random.randint(5,15)
print("Random number between 5 and 15 is %d" %(r1))

import random
r2=random.randint(-10,-2)
print("Random number between -10 and -2 is %d"%(r2))

from random import random
print(random())

import random
sample_list=[1,2,3,4,5]
print("Original list : ")
print(sample_list)
random.shuffle(sample_list)
print("\nAfter the first shuffle : ")
print(sample_list)
random.shuffle(sample_list)
print("\nAfter the second shuffle : ")
print(sample_list)


import statistics
datasets=[5,2,7,4,2,6,8]
x=statistics.mean(datasets)
print("Mean is : ",x)

import statistics
datasets=[4,-5,6,6,9,4,5,-2]
print("Median of data-set is : %s" %
(statistics.median(datasets)))

import statistics
datasets=[2,4,7,7,2,2,3,6,6,8]
print("Calculated Mode %s"%(statistics.mode(datasets)))

import statistics
sample=[7,8,9,10,11]
print("Standard Deviation of sample is %s"%(statistics.stdev(sample)))

import statistics
set1=[4,6,2,5,7,7]
print("Low median od data-set is %s"%(statistics.median_low(set1)))
      
import statistics
dataset=[2,1,7,6,1,9]
print("High median of data-set is %s"%(statistics.median_high(dataset)))










import datetime
c_time=datetime.datetime.now()
print("current time:",c_time.time())
print("Hour:",c_time.hour)
print("Minute:",c_time.minute)
print("Second:",c_time.second)

import datetime
bday=datetime.date(2005,8,26)
print(bday)





import employee 
emp_name=input("Enter name of employee : ")
emp_dep=input("Enter department of employee : ")
emp_sal=input("Enter salary of employee : ")
print("Name : ",employee.name(emp_name))
print("Department : ",employee.dept(emp_dep))
print("Salary : ",employee.sal(emp_sal))


import greetings
greet=input("Enter Morning or Evening: ")
if greet=="Morning":
    greetings.good_morning(greet)
else:
    greetings.good_evening(greet)

import datetime
c_time=datetime.datetime.now()
print("current time:",c_time.time())
print("Hour:",c_time.hour)
print("Minute:",c_time.minute)
print("Second:",c_time.second)

import datetime
bday=datetime.date(2005,8,26)
print(bday)



from student import *
name1=input("Enter name : ")
age2=int(input("Enter the age : "))
mark3=int(input("Enter the marks : "))
print("Name : ",name(name1))
print("Age : ",age(age2))
print("Mark : ",mark(mark3))
print("Grade : ",grade (mark3))

from calculator import *
n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
print("Sum = ",sum(n1,n2))
print("Difference = ",sub(n1,n2))
print("Muliplication = ",mul(n1,n2))
print("Division = ",div(n1,n2))


import file
name=input("Enter the name: ")
file.displayname(name)
file.show()


from calculation import summation
n1=int(input("Enter first number: "))
n2=int(input("Enter second number: "))
print("Sum = ",summation(n1,n2))


from calculation import *
n1=int(input("Enter first number: "))
n2=int(input("Enter second number: "))
print("Sum = ",summation(n1,n2))
print("Multiplication = ",multiplication(n1,n2))
print("Division = ",divide(n1,n2))


'''
