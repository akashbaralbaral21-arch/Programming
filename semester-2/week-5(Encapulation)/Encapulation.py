# Objective: See the problem before the fix.

# Tools: Python 3 and any editor or terminal

# Type the unprotected BankAccount above.
# Set acc.balance = -500 and print it.
# Write down two other classes where a bad value would do real harm.
# Expected result: -500 prints with no error.

class BankAccount:
    def __init__(self, balance):
        self.balance=balance
    def display(self):
        print(f"the balance is {self.balance}")
B=BankAccount(-500)
B.display()

# Class	             Bad value      	        Possible harm
# HospitalPatient	Negative age	           Incorrect medical records and decisions
# Inventory	        Negative stock quantity	   Incorrect inventory and business calculation