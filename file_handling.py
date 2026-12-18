# Task 1: Student Information

# Create a file student.txt and store a student's Name, Age, Course, and Phone Number. Display the stored details.


# student=open("C:\workplace\softwares\programs\student.txt","r")
# print(student.read())
# student.close()



# ---
# Task 2: Word, Line, and Character Counter

# Read a text file and display:

# Total number of lines
# Total number of words
# Total number of characters

# studet=open(r"C:\workplace\softwares\programs\student.txt","r")
# cont=studet.readlines()
# print(cont)
# studet.close()
#lines
studet=open(r"C:\workplace\softwares\programs\student.txt","r")
cont=studet.readlines()
lines=len(cont)
print("Total number of lines",lines)
#words
studet=open(r"C:\workplace\softwares\programs\student.txt","r")
cont=studet.read()
words=len(cont.split())
print("Total number of words",words)
#characters
# studet=open(r"C:\workplace\softwares\programs\student.txt","r")
# cont=studet.read()
# chara=len(cont)
# print("Total number of words",chara)
# studet.close()
# ---
# Task 3: Search a Word

# Accept a word from the user and check whether it exists in a file. Also display how many times it appears.
word=input("Enter a word : ")
studet=open(r"C:\workplace\softwares\programs\student.txt","r")
cont=studet.read()
c=cont.lower()
print(c)
count=c.count(word)
print(count)

