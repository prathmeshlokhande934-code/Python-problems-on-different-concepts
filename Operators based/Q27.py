# Take a three-digit number and reverse it using arithmetic operators.

num=int(input("Enter any number:"))
rev_num=0
while num>0:
    digit=num%10
    rev_num=(rev_num*10)+digit
    num=num//10

print(rev_num)
        