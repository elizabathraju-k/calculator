# 1. Student Performance Analyzer

# Write a Python program using functions to accept marks of 5 subjects for a student and:

# Calculate total marks using a function.
# Calculate percentage using a function.
# Find the highest and lowest marks using functions.
# Determine the grade using a function.
# Display the complete result.

# Condition: Use separate functions for each operation.


def cal_total(*marks):
    return sum(*marks)
def percent(cal_total,out=20):
    return (cal_total/5*out)/100
def high_low(*marks):
    high=max(*marks)
    low=min(*marks)
    return f"highest={high} lowest={low}"
num=[]
for i in range(5):
    n=int(input("Enter mark : "))   
    num.append(n)
no=tuple(num)
print(cal_total(no))
print(percent(cal_total(no)))
print(high_low(no))