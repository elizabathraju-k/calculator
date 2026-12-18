# 1. Student Performance Analyzer

# Write a Python program using functions to accept marks of 5 subjects for a student and:

# Calculate total marks using a function.
# Calculate percentage using a function.
# Find the highest and lowest marks using functions.
# Determine the grade using a function.
# Display the complete result.

# Condition: Use separate functions for each operation.

# def cal_total(*marks):
#     return sum(*marks)
# def percent(cal_total,out=20):
#     return (cal_total/(5*out)/100)
# def high_low(*marks):
#     high=max(*marks)
#     low=min(*marks)
#     return f"highest={high} lowest={low}"
# num=[]
# for i in range(5):
#     n=int(input("Enter mark : "))   
#     num.append(n)
# no=tuple(num)
# print(cal_total(no))
# print(percent(cal_total(no)))
# print(high_low(no))

# 2. Shopping Cart Billing System

# Write a Python program using functions for a shopping cart.

# The user should enter the product name, price, and quantity for multiple products.

# Create functions to:

# Calculate the total price of each product.
# Calculate the total cart amount.
# Apply a discount:
# Above ₹5000 → 20%
# Above ₹3000 → 10%
# Otherwise → No discount
# Calculate GST of 18%.
# Display the final bill.

 # Condition: Each calculation should be handled by a separate function.
# def total_price():

# prod=int(input("Enter the "))

# 3. Number Analysis System

# Write a Python program that accepts a number and uses separate functions to determine whether the number is:

# Prime
# Palindrome
# Armstrong
# Perfect number

# Finally, display all the properties of the given number.

# Example:

# Enter number: 153

# Prime: No
# Palindrome: No
# Armstrong: Yes
# Perfect: No

rev=0

def palindrome(n):
    no=n
    rev=0
    while(n>0):
        d=n%10
        rev=rev*10+d
        n=n//10
    if (rev==no):
        return "Palindrome : Yes"
    else:
        return "Palindrome : No"
def armstrong(n):
    while(n>0):
        d=n//10
        
num=int(input("Enter a number : "))
print(palindrome(num))
































# a=int(input("Enter a : "))
# b=int(input("Enter b : "))
# c=a/b
# print("a/b=%d"%c)
# print("Hi I am other part of the program")

# try:
#     var1=int(input("Enter var1:"))
#     var2=int(input("Enter var2:"))
#     myvar=var1/var2
#     print("result:",myvar)
#     print("hi..")
# except:
#     print("Can't divide with zero")
# print("Outside exception")






























# # Exercise 1: Write a program that takes a string as input and returns the count of vowels (a, e, i, o, u) in the string.

# s=input("Enter a string : ")
# count=0
# for ch in s:
#     if ch in "aeiouAEIOU":
#         count=count+1
# print("Total number of vowels:",count)
# # s=input("Enter a string : ")
# # l=s.lower()
# # print(l)
# # freq={"a":0,"e":0,"i":0,"o":0,"u":0}
# # for ch in l:
# #     if ch in freq:
# #         freq[ch]+=1
# #     else:
# #         freq[ch]=1
# #     print(f"{ch}:{freq[ch]}")



# # Exercise 2: Write a program that takes a list of words as input and returns a new list containing only the words that start with a vowel.
# words=[]
# n_list=[]
# n=int(input("Enter the number of words: "))
# for i in range(n):
#     word=input("Enter the words: ")
#     words.append(word)
# for word in words:
#     if word[0]=="aeiouAEIOU":
#         n_list.append(word)
# print(n_list)
# # Exercise 3: Write a program that takes a number as input and returns True if the number is prime, and False otherwise.

# # Exercise 4: Write a program that takes a list of integers as input and returns the largest and smallest numbers in the list.
# l=[]
# num=int(input("Enter the number of elements: "))
# for i in range(num):
#     n=int(input("Enter elements"))
#     l.append(n)
#     l.sort()
# print(f"Largest number:{l[-1]}\nSmallest number:{l[0]}")
# # Exercise 5: Write a program that takes a string as input and returns True if it is a palindrome (reads the same forwards and backwards), and False otherwise.
# n=int(input("Enter a number: "))
# num=n
# rev=0
# while n>0:
#     d=n%10
#     rev=rev*10+d
#     n=n//10
# print(rev)
# if rev==num:   
#     print(f"{rev} is palindrome")
# else:
#     print(f"{rev} is not palindrome")
# # Exercise 6: Write a program that takes a list of numbers as input and returns the sum and average of the numbers.
# n=int(input("Enter the number of elements: "))
# sum=0
# l=[]
# for i in range(n):
#     num=int(input("Enter the numbers: "))
#     l.append(num)
#     sum=sum+num
# avg=sum/n
# print(sum)
# print(avg)
# # Exercise 7: Write a program that takes a string as input and returns the string in reverse order.
# str=input("Enter a string")
# print(str[::-1])
# # Exercise 8: Write a program that takes two lists as input and returns a new list containing the common elements between the two lists.
# n1=int(input("Enter the number of list 1"))
# n2=int(input("Enter the number of lsit 2"))
# for i in range(n1):
#     num1=int(input("Enter the elements "))
# # Exercise 9: Write a program that takes a list of numbers as input and returns a new list with only the unique elements (removing duplicates).
# # Exercise 10: Write a program that takes a sentence as input and returns the words in the sentence in alphabetical order.
