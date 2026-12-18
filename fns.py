#Create a function that checks whether a customer can withdraw
# a requested amount based on the available account balance
# and minimum balance requirement

def withdraw(req_amt,act_bal,min_bal):
    if (act_bal-req_amt>=min_bal):
        print("User can withdraw")
        print("available balance",act_bal)
    else:
        print("User cant withdraw. User dont have minimum balance")    
withdraw(req_amt=5000,act_bal=10000,min_bal=200)


def withdraw(act_bal,req_amt,min_bal=200):
    if (act_bal-req_amt>=min_bal):
        print("User can withdraw")
        print("available balance",act_bal)
    else:
        print("User cant withdraw. User dont have minimum balance")    

aval_amt=float(input("Enter the available balance:"))
with_amt=float(input("Enter the amount to be withdrawed: "))
withdraw(aval_amt,with_amt)

#loop engineering,

#Create a function that calculates the total ticket cost 
# based on the number of tickets, ticket type(adult,child)
# and applicable discount

def tick(ad,ch,dis):
    p_ad=ad*200
    p_ch=ch*100
    total=(p_ad+p_ch)-dis
    return total

t_adult=int(input("Enter the number of adult: "))
t_child=int(input("Enter the number of child: "))
disc=int(input("Enter the discount amount: "))
tick(t_adult,t_child,disc)
tot=tick(t_adult,t_child,disc)
print(f"total ticket price = ",tot)