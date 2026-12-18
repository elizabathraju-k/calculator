from func_student import *
num=[]
for i in range(5):
    n=int(input("Enter mark"))   
    num.append(n)
no=tuple(num)
print(func_student.cal_total(no))



f1=open("C:\workplace\softwares\programs\hello.txt","r")
print(f1.read())
f1.close()


f1=open("C:\workplace\softwares\programs\hello.txt","rb")
print(f1.read())
f1.close()


f1=open("C:\workplace\softwares\programs\hello.txt","r+")
print(f1.read())
f1.write("\nwelcome")
f1.close()


f1=open("C:\workplace\softwares\programs\hello.txt","rb+")
print(f1.read())
f1.close()

f1=open("C:\workplace\softwares\programs\hello.txt","w")
f1.write("Python")
f1.close()
f1=open("C:\workplace\softwares\programs\hello.txt","r")
print(f1.read())
f1.close()

f1=open("C:\workplace\softwares\programs\hello.txt","wb")
f1.write(b"Python")
f1.close()
f1=open("C:\workplace\softwares\programs\hello.txt","r")
print(f1.read())
f1.close()

f1=open("C:\workplace\softwares\programs\hello.txt","w+")
f1.write("Python")
f1.seek(0)
print(f1.read())
f1.close()


f1=open("C:\workplace\softwares\programs\hello.txt","wb+")
f1.write(b"Python")
f1.seek(0)
print(f1.read())
f1.close()

f1=open("C:\workplace\softwares\programs\hello.txt","a")
f1.write("\nWelcome")
f1=open("C:\workplace\softwares\programs\hello.txt","r")
print(f1.read())
f1.close()

f1=open(r"C:\workplace\softwares\programs\hello.txt","ab")
f1.write(b"\nEliz")
f1.close()
f1=open("C:\workplace\softwares\programs\hello.txt","r")
print(f1.read())
f1.close()

f1=open("C:\workplace\softwares\programs\hello.txt","a+")
f1.write("\nbethhh")
f1.seek(0)
print(f1.read())

f1.close()




















# import re
# txt="The rain in Spain"
# x=re.findall("ai",txt)
# print(x)

# import re 
# txt="The rain in Spain"
# x=re.search("\\s",txt)
# print("The first white-space character is located in position: ",x.start())

# import re
# txt="The rain in Spain"
# x=re.split("\\s",txt)
# print(x)

# import re
# txt="The rain in Spain"
# x=re.sub("\\s",",",txt)
# print(x)

# import re
# txt="hello planet"
# x=re.findall("he..o",txt)
# print(x)

# import re
# txt="hello planet"
# x=re.findall("^hello",txt)
# if x:
#     print("Yes, the string starts with 'hello'")
# else:
#     print("No match")

# import re
# txt="ho heo helo hello"
# x=re.findall("he.+o",txt)
# print(x)

# import re
# txt="heo helo hello"
# x=re.findall("he.?o",txt)
# print(x)

# import re
# txt="helo hello"
# x=re.findall("he.{2}o",txt)
# print(x)

# import re
# txt="hello planet"
# x=re.findall("planet$",txt)
# if x:
#     print("Yes, the string ends with 'planet'")
# else:
#     print("No match")

# import re 
# x=re.findall("[a-n]",txt)
# print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")

# import re
# txt="The rain in Spain"
# x=re.findall("[^arn]",txt)
# print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")


# import re
# txt="The rain in Spain"
# x=re.findall("[0123]",txt)
# print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")

# import re 
# txt="8 times before 11:45 AM"
# x=re.findall("[0-9]",txt)
# print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")

# import re
# txt="8 times before 11:45 AM"
# x=re.findall("[0-5][0-9]",txt)
# print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")

# import re
# txt="8 times before 11:45 AM"
# x=re.findall("[a-zA-Z]",txt)
# print(x)
# if x:
#     print("Yes, there is at least one match!")
# else:
#     print("No match")


# import json
# x={
#     "name":"John",
#     "age":30,
#     "married":True,
#     "divorced":False,
#     "children":("Ann","Billy"),
#     "pets":None,
#     "cars":[
#         {"model":"BMW 230","mpg":27.5},
#         {"model":"Ford Edge","mpg":24.1}
#     ]
# }
# print(json.dumps(x,indent=4))


# import json
# x={
#     "name":"John",
#     "age":30,
#     "married":True,
#     "divorced":False,
#     "children":("Ann","Billy"),
#     "pets":None,
#     "cars":[
#         {"model":"BMW 230","mpg":27.5},
#         {"model":"Ford Edge","mpg":24.1}
#     ]
# }
# print(json.dumps(x,indent=4,separators=(".","=")))


# import json
# x={
#     "name":"John",
#     "age":30,
#     "married":True,
#     "divorced":False,
#     "children":("Ann","Billy"),
#     "pets":None,
#     "cars":[
#         {"model":"BMW 230","mpg":27.5},
#         {"model":"Ford Edge","mpg":24.1}
#     ]
# }
# print(json.dumps(x,indent=4,sort_keys=True))


# import json
# x='{"name":"John","age":30,"city":"New York"}'
# y=json.loads(x)
# print(y)
# print(y["age"])


# import json
# x={
#     "name":"John",
#     "age":30,
#     "city":"New York"
# }
# y=json.dumps(x)
# print(y)
