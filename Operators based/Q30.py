# Take an amount in rupees and calculate the number of 500,200,100 and reamaning notes required.

amount=int(input("Enter the amount: "))

# for notes of 500 and calculating remaing ammount
notes_of_500=amount//500
amount=amount-(notes_of_500*500)

# for notes of 200 and calculating remaning amount
notes_of_200=amount//200
amount=amount-(notes_of_200*200)

# for notes of 100 and calculating remaning amount
notes_of_100=amount//100
amount=amount-(notes_of_100*100)

# for printing notes required
print(f"There are {notes_of_500} notes of 500,{notes_of_200} notes of 200,{notes_of_100} notes of 100 and remaing amount is {amount}")
