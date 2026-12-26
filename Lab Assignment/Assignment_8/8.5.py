# In python define a class BankAccount with the following attributes:
# – Account number
# – Account holder name
# – Balance
# Define methods to:
# 1
# Create and initialize objects using __init__()
# 2
# Deposit an amount, where amount is passed as parameter
# 3
# Withdraw an amount only if sufficient balance is available. (pass amount as parameter)
# 4
# Display the account details using __str__()

class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no=acc_no
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self, amount):
        if amount<=self.balance:
            self.balance-amount
            print("Amount withdrawn successfully!")
        else:
            print("insufficient balance")
    def __str__(self):
        print(f'''Account number: {self.acc_no}\n
              Name: {self.name}\n
              Balance: {self.balance}''')
        
b=BankAccount(10101,'x',30000)
b.deposit(2000)
b.withdraw(4000)