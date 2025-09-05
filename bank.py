"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""
class BankAccount:
    def __init__(self, name, start_balance):
        self.name = name
        self.balance = start_balance  

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f" {self.balance}")
        else:
            print("Deposit amount must be above 0.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f" {self.balance}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be above 0.")

    def get_balance(self):
        return self.balance

acc = BankAccount("Jane", 2000)
print(acc.name)               
print(acc.get_balance())    
acc.deposit(300)            
acc.withdraw(500)             
acc.withdraw(2000)            

print(acc.get_balance())      