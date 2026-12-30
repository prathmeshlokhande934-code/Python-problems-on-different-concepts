# Start with a bank balance and perform a withdrawal using -=.
class account:
    def __init__(self):
        self.bank_balance=100

    def withdrawal(self,amount):
        self.bank_balance-=amount
        return self.bank_balance

a1=account()
print(a1.withdrawal(50))
a2=account()
print(a2.withdrawal(25))



    
