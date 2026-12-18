"""Q10. Student Management System (List + Dictionary)
Problem:
Store student details using dictionaries inside a list. Display:
•    Student with highest marks
•    Average marks
•    Students scoring above average
•    Students sorted by marks (descending)
Sample Input
Enter number of students:
4

Enter details

101 Rahul 88
102 Anu 92
103 Vivek 75
104 Arya 95
Expected Output
Topper:
Arya - 95

Average Marks:
87.5

Students Above Average

Rahul
Anu
Arya

Students Sorted by Marks

Arya - 95
Anu - 92
Rahul - 88
Vivek - 75"""

l_students=[]
total=0
num=int(input("Enter number of students:\n"))
for i in range(num):
    print("Enter details\n")
    no,name,mark=input().split()
    student={
        "id":int(no),
        "name":name,
        "marks":int(mark)
    }
    l_students.append(student)
for i in l_students:
    total+=i["marks"]
average=total/len(l_students)
print("Average Marks:")
print(average)
print("Students Above Average\n")
for i in l_students:
    if i["marks"]>average:
        print(i["name"])
print("Students Sorted by Marks\n")
l_students.sort(key=lambda x: x["marks"], reverse=True)

for i in l_students:
    print(i["name"],"-",i["marks"])