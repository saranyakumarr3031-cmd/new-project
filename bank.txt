class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        self.balance = self.balance - amount

    def display(self):
        print(self.name, "Balance:", self.balance)
b1 = Bank("saran", 1000)
b1.deposit(500)
b1.display()