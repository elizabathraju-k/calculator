def hello():
    print("Hello World")
hello()

def greet():
    print("Welcome to python programming")
greet()

def details(name,course):
    print(name)
    print(course)
details("Elizabath","BCA")

def add(a,b):
    print(a+b)
add(5,7)

def square(a):
    print(a*a)
square(5)

def even():
    for i in range(1,11):
        if i%2==0:
            print(i)
even()

def change_list(mylist):
    mylist.append(20)
    mylist.append(30)
    print(mylist)
mylist1=[10,20,30,40]
change_list(mylist1)
print(mylist1)

def numbers(n1,n2):
    print(n1)
    print(n2)
numbers(10,20)

#create a function numbers() that returns 10 and 20
def numbers(n1,n2):
    return(n1,n2)

n1,n2=numbers(10,20)
print(n1)
print(n2)

#create a function calculate (a,b) return sum and product of two numbers
def calculate(a,b):
   return a+b,a*b
sum,diff=calculate(2,5)
print(sum,diff)
#find largest (numbers)-> accept list of numbers and return the largest numbers



