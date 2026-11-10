# Take a three-digit number and calculate the sum of its digits using arithmetic operators.

num=int(input("Enter any number:"))

digit=0
sum=0
while num>0:
    digit=num%10
    sum=sum+digit
    num=num//10


print(sum)