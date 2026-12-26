# Objective: Protect a class and its constructor.

# Tools: Python 3 and any editor or terminal

# Type the fixed BankAccount.
# Add withdraw() that refuses to take the balance below zero.
# Test deposit(-50), withdraw(5000), then BankAccount(-500) and stop the last one.
# Expected result: Bad deposits and withdrawals are rejected; the negative start raises an error.


class BankAccount:
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
        else:
            self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.__balance:
            print("Insufficient funds.")
        else:
            self.__balance -= amount

    def display(self):
        print(f"Account balance: {self.__balance}")


B = BankAccount(10000)

B.deposit(-50)
B.withdraw(5000)
B.display()

# This will raise an error and stop execution.
B = BankAccount(-500)

        