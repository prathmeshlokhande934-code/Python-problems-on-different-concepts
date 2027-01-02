# Start with a shopping cart total and apply multiple additions and deductions using assignment operators.

class Mart:
   
    cart=0
    
    def add_iteam_prise(self,iteam_prise):
        Mart.cart+=iteam_prise

    def add_discount(self,discount):
        Mart.cart-=discount
        return Mart.cart

product1=Mart()
product1.add_iteam_prise(100)

product2=Mart()
product2.add_iteam_prise(200)

product3=Mart()
product3.add_iteam_prise(300)

discount=Mart()
print(discount.add_discount(100))
#also can be soved usnig only function
    


