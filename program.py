

"""create a tuple with marks of students and
 count how many students scored above average
"""
marks=(12,23,14,16,13,19,20)
avg=sum(marks)/len(marks)
print(avg)
count=0
for i in marks:
   if i > int(avg):
      count+=1
print("Average",avg)
print("students scored above average",count)


"""accept a string and create dictionary containing
each word and its frequency
"""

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
      


"""Accept a list of integers and 
create a list containing only prime numbers
"""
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






