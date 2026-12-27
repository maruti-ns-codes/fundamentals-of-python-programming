class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposite(self, amount):
        if amount>0:
            self.__balance += amount

account = BankAccount(10000)
account.deposite(5000)
print("Balance:",account.balance)
