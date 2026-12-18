
import os
loc=os.getcwd()
print("Current working directory",loc)
files=os.listdir()
print("Files available :")
for file in files:
    print(file)
os.mkdir("")
print("Folder Created Successfully")
print("Before Changing : ")
print(os.getcwd())
os.chdir("files")
print("After Changing : ")
print(os.getcwd())



# 1.single expression
# 2. cube=lambda n:n**3
# print(cube(6)
# 3.