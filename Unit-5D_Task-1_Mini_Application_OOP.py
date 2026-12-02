class BankAccount:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. Balance: {self.balance}")
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance -= amount
            print(f"Withdrawn {amount}. Balance: {self.balance}")
    def display(self):
        print(f"Acc: {self.acc_no}, Name: {self.name}, Balance: {self.balance}")

acc = BankAccount(101, "Sai", 1000)
acc.display()
acc.deposit(500)
acc.withdraw(200)
acc.withdraw(5000)
acc.display()
