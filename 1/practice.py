
# (Question 1)to ask for two numbers and perform basic arithmetic operations
Aakash_num1 = int(input("enter a first number:   "))
Aakash_num2 = int(input("enter a second number:   "))
print(Aakash_num1 + Aakash_num2)
print(Aakash_num1 - Aakash_num2)
print(Aakash_num1 * Aakash_num2)
if Aakash_num2 != 0:
    print(Aakash_num1 / Aakash_num2)
    print(Aakash_num1 % Aakash_num2)
    print(Aakash_num1 // Aakash_num2)
else:
    print("Division by zero is not possible.")
print(Aakash_num1 ** Aakash_num2)


#(Question-2)Create a tip calculator
Aakash_bill = float(input("enter a bill amount    "))
Aakash_tip = float(input("enter a tip percentage    "))
Aakash_tipamt = Aakash_bill * Aakash_tip / 100
Aakash_total = Aakash_bill + Aakash_tipamt
print(f"The tip amount is: {Aakash_tipamt}")
print(f"The total amount is : {Aakash_total}")


#(Question-3)To check if the number is even or odd
Aakash_num = int(input("enter a number:"))
if Aakash_num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")


#(Question-4)to ask user name and age and simply print it using f-string
Aakash_name = input("enter your name :")
Aakash_age = int(input("enter your age:"))
print(f'Hello {Aakash_name}, you are {Aakash_age} years old.')


#(Question-5)to ask for a temperature in Celsius and convert it to fahrenheit
Aakash_C = float(input("enter a temperature in celsius:"))
Aakash_F = Aakash_C * 9 / 5 + 32
print(f"The temperature in fahrenheit is: {Aakash_F}")


#(Question-6) To ask for 3 items and their price, display each item and the total
Aakash_item1 = float(input("enter the price of item 1: "))
Aakash_item2 = float(input("enter the price of item 2: "))
Aakash_item3 = float(input("enter the price of item 3: "))
Aakash_total = Aakash_item1 + Aakash_item2 + Aakash_item3
print(f"The price of item 1 is: {Aakash_item1}")
print(f"The price of item 2 is: {Aakash_item2}")
print(f"The price of item 3 is: {Aakash_item3}")
print(f"The total price is: {Aakash_total}")


#(Question-7)to ask for a username and password and print "Access granted" only if both are correct
Aakash_user = input("enter you username:").upper()
Aakash_pass = input("enter your password:").upper()
if Aakash_user == "AAKASH" and Aakash_pass == "I LOVE PYTHON":
    print("Access granted")
else:
    print("Access denied")


#(Question-8)to check if the number is between 1 and 100
Aakash_num = int(input("enter a number:"))
if Aakash_num >= 1 and Aakash_num <= 100:
    print("The number is between 1 and 100")
else:
    print("The number is not between 1 and 100")


#(Question-9)to write a program that checks if a year is a leap year
Aakash_year = int(input("enter a year:"))
if (Aakash_year % 4 == 0 and Aakash_year % 100 != 0) or (Aakash_year % 400 == 0):
    print(f"{Aakash_year} is a leap year")
else:
    print(f"{Aakash_year} is not a leap year")


#(Question-10)to ask for a number and check if it is positive, negative or zero
Aakash_num = int(input("enter a number:"))
if Aakash_num > 0:
    print("The number is positive")
elif Aakash_num < 0:
    print("The number is negative")
else:
    print("The number is zero")
Aakash_score = int(input("enter your score:"))
if Aakash_score >= 90:
    print("A")
elif Aakash_score >= 80:
    print("B")
elif Aakash_score >= 70:
    print("C")
elif Aakash_score >= 60:
    print("D")
else:
    print("F")


#(Question-11)to ask for the age of a person and determine the ticket price
Aakash_age = int(input('enter your age:'))
if Aakash_age < 12:
    Aakash_price = 5
elif Aakash_age < 64:
    Aakash_price = 10
else:
    Aakash_price = 7
print(f'The ticket price is: {Aakash_price}')


#(Question-12) Print the multiplication table for any number (1 to 10) using a for loop.
Aakash_num = int(input("enter a number:"))
for Aakash_i in range(1, 11):
    print(f"{Aakash_num} x {Aakash_i} = {Aakash_num * Aakash_i}")


#(Question-13) Loop through a list of 5 names and print each with its position
Aakash_names = ["Alice", "Bob", "Charlie", "David", "Eve"]
for Aakash_i, Aakash_name in enumerate(Aakash_names):
    print(f"Position {Aakash_i}: {Aakash_name}")


#(Question-14)Calculate the sum of all even numbers from 1 to 50 using range().
Aakash_sum = 0
for Aakash_i in range(1, 51):
    if Aakash_i % 2 == 0:
        Aakash_sum += Aakash_i
    else:
        continue
print(f"The sum of all even numbers from 1 to 50 is: {Aakash_sum}")

#(Question-15)Write a countdown from 10 to 1 using a while loop, then print "Liftoff!"
Aakash_countdown = 10
while Aakash_countdown > 0:
    print(Aakash_countdown)
    Aakash_countdown -= 1
    if Aakash_countdown == 0:
        print("Liftoff!")
        break

#(Question-16)Keep asking the user for a password until they enter "secret123".
Aakash_password = ""
while Aakash_password != "secret123":
    Aakash_password = input("Enter the password: ")
    if Aakash_password == "secret123":
        print("Access granted")
        break
    
#(Question-17)Create a simple number guessing game: pick a number, let the user guess until correct.
import random
Aakash_number = random.randint(1, 100)
while True:
    Aakash_guess = int(input("Guess the number between 1 and 100: "))
    if Aakash_guess < Aakash_number:
        print("Too low! Try again.")
    elif Aakash_guess > Aakash_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number.")
        break   
    
#(Question-18)Write a function is_even(number) that returns True if the number is even, False otherwise.
def is_even(Aakash_number):
    return Aakash_number % 2 == 0
print(is_even(4))  # True
print(is_even(5))  # False
print(is_even(0))  # True

#(Question-19)Create a function calculate_area(length, width) that returns the area. 
# Use it to calculate areas of 3 different rectangles.
def calculate_area(Aakash_length, Aakash_width):
    return Aakash_length * Aakash_width
print(calculate_area(5, 10))  # 50
print(calculate_area(3, 7))   # 21
print(calculate_area(4, 6))   # 24

#(Question-20)Write a function create_receipt(item, price, quantity) that returns a formatted string with the total.
def create_receipt(Aakash_item, Aakash_price, Aakash_quantity):
    Aakash_total = Aakash_price * Aakash_quantity
    return f"Item: {Aakash_item}\nPrice: ${Aakash_price:.2f}\nQuantity: {Aakash_quantity}\nTotal: ${Aakash_total:.2f}"