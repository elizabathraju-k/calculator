#1.
n=[]
dupli=[]
num=int(input("Enter the number of elements: "))
for i in range(num):
    n1=int(input("Enter the elements"))
    n.append(n1)
print(n)
num=set(n)
print(num)
n=list(num)
print(n)
for i in n:
    if i not in dupli and n.count(i)>0:
        dupli.append(i)
print(dupli)
#2.
lar=0
lis=[]
n=[]
num=int(input("Enter the number of elements"))
for i in range(num):
    n1=int(input("Enter the elements: "))
    n.append(n1)
    if n.count(i)>0 and i>lar:
        lis.append(i)
print(lis)

#2.
n=[]
sm=n[i]
l1=[]
num=int(input("Enter the number of elements"))
for i in range(num):
    n1=int(input("Enter the elements: "))
    n.append(n1)
    if sm>i:
        sm=i
        li.append(i)
a=list(n)
print(a)

    

#2.
lar=n[0]
lis=[]
num=int(input("Enter the number of elements"))
for i in range(num):
    n1=int(input("Enter the elements: "))
    n.append(n1)
    if n.count(i)>0 and i>lar:
        lis.append(i)
        print()

#4.
n=[]
