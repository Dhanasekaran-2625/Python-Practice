import math
import random
from datetime import date, datetime

num = int(input("Enter a number: "))

print("Square root:", math.sqrt(num))
print("Factorial:", math.factorial(num))
print("Ceiling:", math.ceil(num))
print("Floor:", math.floor(num))


secret = random.randint(1, 50)

while True:
    guess = int(input("Guess the number (1-50): "))
    if guess > secret:
        print("Too High")
    elif guess < secret:
        print("Too Low")
    else:
        print("Correct! You guessed it.")
        break


dob_str = input("Enter your date of birth (DD-MM-YYYY): ")
dob = datetime.strptime(dob_str, "%d-%m-%Y").date()
today = date.today()

age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print("Date of Birth:", dob.strftime("%d-%m-%Y"))
print("Age:", age, "years")