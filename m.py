"""Q8. Department-wise Salary Summary (Dictionary)
Problem:
Given employee records, display each department's total salary, average salary, and employee count.
Sample Input
Enter number of employees:
5

Enter employee details

A HR 30000
B IT 50000
C IT 45000
D HR 35000
E Sales 40000
Expected Output
Department Summary

HR
Total Salary : 65000
Average Salary : 32500
Employees : 2

IT
Total Salary : 95000
Average Salary : 47500
Employees : 2

Sales
Total Salary : 40000
Average Salary : 40000
Employees : 1

"""





"""create 2 dictionary with product and price and merge them if the price is higher keep them

"""
dict1={
    "notebook":20,
    "pen":10,
    "pouch":25
}
dict2={
    "pen":5,
    "scale":20,
    "eraser":10
}


for x in dict2:
    if x in dict1:
        if dict2[x]>dict1[x]:
            dict1[x]=dict2[x]
    else:
        dict1[x]=dict2[x]  
print(dict1)

n=[]
prime=[]
num=int(input("Enter the limit: "))
for i in range(num):
    a=int(input("Enter the elements: "))
    n.append(a)
    count=0
    for j in range(1,a+1):
        if a%j==0:
            count+=1
    if count==2:
       prime.append(a)
print(prime)
print(n)
    



str=input("Enter a string: ")
n=str.split()
freq={}
for ch in n:
    if ch in freq:
      freq[ch]+=1
    else:
       freq[ch]=1
print("Word frequency:")
for word in freq:
   print(word,":",freq[word])
      


"""create 2 dictionary with product and price and merge them if the price is higher keep them

"""
dict1={
    "notebook":20,
    "pen":10,
    "pouch":25
}
dict2={
    "pen":5,
    "scale":20,
    "eraser":10
}


for x in dict2:
    if x in dict1:
        if dict2[x]>dict1[x]:
            dict1[x]=dict2[x]
    else:
        dict1[x]=dict2[x]  
print(dict1)

