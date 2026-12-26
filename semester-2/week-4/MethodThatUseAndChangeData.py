# Objective: Extend the bank account.

# Tools: Python 3 and any editor or terminal

# Type the BankAccount class from this topic.
# Add check_balance() that prints the balance.
# Deposit 500, withdraw 200, withdraw 400, then check the balance.
# Expected result: 500, 300, Insufficient funds., then 300.

# Evaluation: Correct numbers; check_balance only prints.

class BankAccount:
    balance=0
    def check_balance(self):
        print(f"your balance is {self.balance}")
    def Deposite(self, deposite):
        self.balance=self.balance+deposite
    def withdraw(self, withdraw):
        if withdraw > self.balance:
            print("insufficient balance")
        else:
            self.balance=self.balance-withdraw

    
B=BankAccount()
B.Deposite(500)
B.check_balance()
B.withdraw(200)
B.check_balance()
B.withdraw(400)
B.check_balance()
