#Name mangling in Python is a mechanism that transforms attributes starting with double underscores into names containing the class name, helping prevent accidental access and name conflicts in inheritance.
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited:", amount)
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Invalid withdrawal amount")
    def get_balance(self):
        return self.__balance
account = BankAccount(10000)
account.deposit(5000)
account.withdraw(3000)
print("Current Balance:", account.get_balance())
