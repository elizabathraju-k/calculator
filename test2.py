str=input("Enter a string")
print(str[::-1])

n=int(input("Enter a number: "))
num=n
rev=0
while n>0:
    d=n%10
    rev=rev*10+d
    n=n//10
print(rev)
if rev==num:   
    print(f"{rev} is palindrome")
else:
    print(f"{rev} is not palindrome")

n=int(input("Enter the number of elements: "))
sum=0
l=[]
for i in range(n):
    num=int(input("Enter the numbers: "))
    l.append(num)
    sum=sum+num
avg=sum/n
print
print(avg)


n=int(input("Enter a number: "))
num=n
rev=0
while n>0:
    d=n%10
    rev=rev*10+d
    n=n/10
if rev==num:   
  print(f"{rev} is palindrome")
else:
    print(f"{rev} is not palindrome")
numbers=[]
n=int(input("Enter the number of elements : "))
for i in range(n):
    num=int(input("Enter the elements :"))
    numbers.append(num)
x=set(numbers)
order=list(x)
order.sort()
print("ordered list: ",order)
print("Second largest is:",order[-2])

