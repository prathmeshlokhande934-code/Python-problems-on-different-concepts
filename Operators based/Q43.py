# Start with a bank balance and perform a deposit using +=.
class Account:
    def __init__(self):
        self.bank_balance=0
    def deposite(self,ammount):
        self.bank_balance+=ammount

    def show_bank_balance(self):
        return self.bank_balance

A1=Account()
A1.deposite(1000)
print(f"Balance of Account A1 after deposite:",A1.show_bank_balance())
# A1.deposite(100000)
# A1.show_bank_balance()

A2=Account()
A2.deposite(100)
print(f"Bank balance for account A2:",A2.show_bank_balance())
