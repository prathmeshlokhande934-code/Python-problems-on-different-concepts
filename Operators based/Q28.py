# Take a four-digit number and find the sum of all its digits.
num=int(input("enter any 4 digit number: "))
sum=0
while num>0:
  digit=num%10
  sum=sum+digit
  num//=10

print(sum)  
