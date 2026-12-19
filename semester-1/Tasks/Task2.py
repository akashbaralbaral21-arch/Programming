# 1. Define the term type conversion. Explain the difference between implicit and explicit
# type conversion.

# 2. Write short notes on pure function and impure function

# 3. Explain the terms dump and dumps with example

# 4. Explain the terms load and loads with example

# 5. A text file python.txt contains alphanumeric text. Write a program that reads this text
# file and writes to another file python1.txt entire file except the numbers or digits in
# the file.

# 6. Write a function in python to count the number of lines from a text file "story.txt"
# which is not starting with an alphabet "T". Example: If the file "story.txt" contains the
# following lines:
# A boy is playing there.
# There is a playground.
# An aeroplane is in the sky.
# The sky is pink.

# 7. Write a Python program to print the alphabet pattern 'A'.

# Expected Output:

#    ***
#   *   *
#   *   *
#   *****
#   *   *
#   *   *
#   *   *

# 8. Explain the working process of binary search with one example

# 9. A text file number.txt contains alphanumeric text. Write a program that reads this text
# file and writes to another file number1.txt entire file except the numbers or digits in
# the file.

# 10. Write any five difference between compiler and interpreter

# 11. Write any five difference between high level language and low level language

# 12. Write a python program to construct the following pattern, using a nested for loop.

#     *
#    * *
#   * * *
#  * * * *
# * * * * *
#  * * * *
#   * * *
#    * *
#     *

# 13. Define the term recursion? Write a program to enter any string from the user and
# display the reverse of the entered string using recursion

# 14. Define isinstance() function. Mention the difference between the write mode and
# append in file handling.

# 15. What is function? List out seven advantages of function and 3 disadvantages of
# function

# 16. Rewrite the following code using while loop.

# def multiplylist(inputlist):
#     mul=1
#     n=len(inputlist)
#     for i in range(n):
#         mul=mul*inputlist[i]
#     return mul
# print(multiplylist([5,4,3,2,1]))

# 17. Build a number guessing game where the correct number is 7. The user keeps
# guessing until they get it right. Write a program using a while loop and if statement to
# give feedback like Too high or Too low until the correct guess is made

# 18. A health application needs to calculate the Body Mass Index of users to provide health
# insights. The formula to compute BMI is: Write a Python program that: a) Takes
# weight and height as input from the user. b) Calculates the BMI using the above
# formula. c) Prints the BMI value rounded to 2 decimal places

# 19. Identify the symbol used for Bitwise XOR and Bitwise Left Shift

# 20. You are developing a scoring system for a game where each level has a score assigned.
# The scores are stored in a list in reverse order of play. Write a Python program that:
# Uses a for loop to calculate the sum of all scores stored in the list numbers = [8, 7, 6,
# 5, 4, 3, 2, 1]. Ignores any even numbers sum only the odd scores. Finally, print the total
# score obtained from odd-numbered levels only.

# 21. You are developing a data-cleaning tool for a messaging application. The application
# collects user input which may contain special characters like @, #, !, %, etc., which
# could be problematic during processing or searching. To sanitize this input, your task
# is to replace all special characters with a # symbol, while keeping letters and digits
# unchanged. Write a Python program that: Accepts a string input from the user.
# Replaces all non-alphanumeric characters with #. Prints the cleaned string

# 22. removal bad characters from the given string. Given bad_chars = [';', ':', '!', "*"], string
# = "py;th* o:n ! ;py * t*h:o !n". Expected output = pythonpython. Implement using while
# loop

# 23. Name the three modes in which file can be opened in python?

# 24. Write a program to read first 5 characters from a file name 'softwarica.txt'?

# 25. Accept five names from the user and write in a file 'softwarica.txt' (each name should
# write in separate line)

# 26. Write a python program to get the Fibonacci series between 0 to 50 using while loop.

# 27. Write a python program to get the Fibonacci series between 0 to 50 using for loop.

# 28. program to check given number is Armstrong or not

# 29. Write a function in Python to count and display the total number of words in a text
# file.

# 30. Generate a Python list of all the even numbers between 4 to 30

# 31. Explain pickling and unpickling with example.

# 32. Explain the use of with statement in file handling with example.

# 33. Identify four errors and suggest how they could be fixed

# a=[1,3,5,7]
# sum=0
# i=0
# While i<len(a):
#     sum + = a[i]
#     i + = 1
# print(Sum)

# 34. Identify three error

# b = [1, 2, 3, 4]
# total = 0
# for j in range(5):
#     Total += b[j]
# print(Total)

# 35. Write a python program using for loop to check whether a user typed number is Prime
# or not.

# 36. A company decided to give bonus of 5% to employee if his/her year of service is more
# than 5years. Ask user for their salary and year of service and print the net bonus
# amount.

# 37. A school decided to replace the desks in three classrooms. Each desk sits
# two students. Given the number of students in each class, print the smallest
# possible number of desks that can be purchased. The program should read
# three integers: the number of students in each of the three
# classes, a, b and c respectively.
# Hint. In the first test there are three groups. The first group has 20 students
# and thus needs 10 desks. The second group has 21 students, so they can
# get by with no fewer than 11 desks. 11 desks are also enough for the third
# group of 22 students. So, we need 32 desks in total.

# 38. N students take K apples and distribute them among each other evenly. The
# remaining (the indivisible) part remains in the basket. How many apples will
# each single student get? How many apples will remain in the basket? The
# program reads the numbers N and K. It should print the two answers for the
# questions above.

# 39. Accept the age, gender ('M', 'F'), number of days and display the wages
# accordingly.

# Age              Gender   Wage/day
# >=18 and <30       M        700
#                    F        750
# >=30 and <=40      M        800
#                    F        850

# 40. Define the terms indentation. You are managing an e-commerce
# inventory database. Given a list of product dictionaries, write a
# Python program using a filter() and lambda function to extract and
# display only the products that are currently in stock (instock: True)

# products = [
# {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
# {'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock': False}
# ]

# 41. Write a Python function called sanitize_message() that cleans a user's input
# by replacing all non-alphanumeric characters with a hash symbol (#).
# Requirements:
# Ask the user to type in a message using the input() function.
# Check each character in the string:
# If it is a letter or a number, keep it.
# If it is a space or a special character (like !, @, $, %), change it to #.
# Join the processed characters back into a single string.
# Print the final result.

# 42. Is python compiled or interpreted programming language? Explain with diagram

# 43. Develop a Python program for managing product inventory using a dictionary
# stored in a list.
# 1. Initialize inventory as a list of dictionaries: [{'name': 'Laptop', 'price':
# 50000, 'quantity': 5}]
# 2. Menu options:
# Add new product (name, price, quantity)
# View all products in a formatted table
# Update product details (by product name)
# Delete a product
# Calculate total inventory value
# Exit
# 3. Ensure price and quantity are positive numbers
# 4. Prevent duplicate product names
# 5. Show confirmation messages for all operations

# 44. You are writing a small module for a banking app. You need to create a way to handle
# withdrawals so that the program doesn't just crash or allow negative balances when a
# user tries to take out too much money. Write a function withdraw_money that takes two
# arguments: balance and amount. If the user asks for more than they have, use raise
# ValueError to stop the transaction and explain why it failed. If they have enough money,
# return the new balance. Write a test block using try, except, and else. Set the starting
# balance to 100 and try to withdraw 500. If the function triggers an error, catch it and print
# the error message. If it succeeds, print the remaining balance.

# 45. Write a Python program to manage a small dictionary of words and their meanings.
# The program should start by asking the user how many operations (turns) they want to
# perform. For each turn, provide a menu with the following options:
# Prompt the user for an action (1, 2, 3, or 4)
# For option 1: Prompt for a word and meaning. If the word already exists,
# print "Word already exists." Otherwise, add it to the dictionary and set.
# For option 2: Print all words and meanings in alphabetical order (Word:
# apple, Meaning: A type of fruit). For option 3: Prompt for a word to remove. If it exists, remove it from the
# dictionary and set; otherwise, print 'Word not found.'
# For option 4: Print exit and stop. Requirements:
# Use for loop to control the number of operations.
# Use a Dictionary to store word-meaning pairs.
# Use a Set to keep track of unique words added.
# At the very end of the program, print the final set of unique words.

# 46. Write short notes on map, filter and reduce with example

# 47. The Python Code below which is supposed to display the 50 random integer
# number from 1 to 100, contains three errors. Identify them and suggest how
# they could be fixed.

# 48. Accept input from user If given number is a multiple of both 3 and 5 prints
# Fizz Buzz instead of number If given number is a multiple of 3 but not 5
# prints Fizz instead of number If given number is a multiple of 5 but not 3
# prints Buzz instead of number If given number is not multiple of 3 or 5
# prints value as usual.

# 49. Create a Contact Book application to store and manage contact information.

# Task
# > Add Contact: Add new contacts with name, phone number, and email
# > View All Contacts: Display all contacts with their details
# > Update Contact: Modify an existing contact's information by index
# > Delete Contact: Remove a contact by index
# > Search Contact: Find contacts by name (case-insensitive search)
# > Exit: Exit the program

# Note
# > Use a list of dictionaries
# > Store contacts as dictionaries: [{'name': 'ram', 'phone': '9899999999', 'email': 'ram123@email.com'}]
# > Main menu with while True
# > Use while loop for iterations
# > Validate phone numbers (must be 10 digits)
# > Validate email format (must contain @)
# > Start with 2 pre-populated contacts
# Example:
# contact_details = [{'name': 'ram', 'phone': '9899999999', 'email': 'ram123@email.com'}, {'name': 'sita', 'phone': '1122334455', 'email': 'sita324@email.com'}]

# 50. Explain append and extend method with example

# 51. Name the three modes in which file can be opened in python?