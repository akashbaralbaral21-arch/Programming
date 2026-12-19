# # number=int(input("Enter a number: "))
# # result= 100/number
# # print(f"Result: {result}")

# # using try and except block to handle the exception

# from langsmith import expect


# try:
#     number=int(input("Enter a number: "))
#     result= 100/number
#     print(f"Result: {result}")
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     print("Error: Invalid input. Please enter a valid number."  )
    
# #easy method to handle all the exceptions
# except Exception as e:
#     print(f"An unexpected error occurred: {e}")

# #TYPES OF ERROR IN THIS CODE:
# try:
#     with open("file.txt", "r") as file:
#         content = file.read()
#         number = int(content)
#         result = 100 / number
#         print(f"Result: {result}")
# except FileNotFoundError:
#     print("Error: The file 'file.txt' was not found.")
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except ValueError:
#     print("Error: Invalid content in the file. Please ensure it contains a valid number.")


# def addnumbers(num1, num2):
#     try:
#       return num1 + num2
#     except TypeError:
#         return "Error: Both inputs must be numbers."
# print(addnumbers(10, 20))  # Valid input
# print(addnumbers(10, "20"))  # Invalid input
# print(addnumbers("10", "20"))  # Invalid input
# print(addnumbers(10, 20.5))  # Valid input
# print(addnumbers(4, "a"))


# #RAISE EXCEPTION
# def divide_numbers(num1, num2):
#     if num2 == 0:
#         raise ValueError("Error: Division by zero is not allowed.")
#     return num1 / num2

# # Raise keyword () is used to raise an exception explicitly in Python. It allows you to create custom error messages and handle specific error conditions in your code. In the example above, if the second number (num2) is zero, a ValueError is raised with a custom message.
# def withdraw_money(balance, amount):
#     if amount > balance:
#         raise ValueError("Error: Insufficient funds.")
#     balance -= amount
#     return balance

# try:
#     new_balance = withdraw_money(1000, 1500)
    
# except ValueError as e:
#     print(e)
# else:
#     print(f"Withdrawal successful. New balance: {new_balance}")

# class InsufficientFundsError(Exception):
#     pass
# def withdraw_money(balance, amount):
#     if amount > balance:
#         raise InsufficientFundsError("Error: Insufficient funds.")
#     balance -= amount
#     return balance

# try:
#     new_balance = withdraw_money(1000, 1500)
# except Exception as e:
#     print(e)
    
# else:
#     print(f"Withdrawal successful. New balance: {new_balance}")
    
# we use class for user-defined exception to create custom exceptions that are specific to our application or domain.
# By defining a custom exception class, we can provide more meaningful error messages and handle specific error conditions in a more organized manner. 
# In the example above, we created a custom exception called InsufficientFundsError to indicate that there are insufficient funds for a withdrawal operation. 
# This allows us to differentiate between different types of errors and handle them accordingly in our code.
    
# to create a function and ask for age as an argument implement validation logic within the function if the age is less then 0 rise value error with message age cannot be negative. if the age is between 0 and 17 permissionError with the message uswer muust be 18 use class for user-defined exception to create custom exceptions that are specific to our application or domain.
class AgeError(Exception):
    pass
def validate_age(age):
    if age < 0:
        raise AgeError("Age cannot be negative.")
    elif age < 18:
        raise AgeError("User must be at least 18 years old.")
    else:
        return "Registration successful."
try:
    age = int(input("Enter your age: "))
    print(validate_age(age))
except AgeError as e:
    print(e)

    
