# Start with a bank balance and perform a withdrawal using -=.
class account:
    def __init__(self):
        self.bank_balance=100

    def withdrawal(self,amount):
        if amount<=self.bank_balance and amount>0:
            self.bank_balance-=amount
            return self.bank_balance
        
        elif amount>self.bank_balance:
            return "Insufficient Balance!..."
        
        elif amount<0:
            return "Invalid Input!...Plese enter a valid input"

        else:
            return "No Money Withdrawal." 
         
a1=account()
print(a1.withdrawal(50))

# a2=account()
# print(a2.withdrawal(25))

a3=account()
print(a3.withdrawal(125))

a4=account()
print(a4.withdrawal(-50))



    
