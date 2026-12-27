class BankAccount:
    def __init__(self,balance):
        self.__balance = balance

    def dipo(self,amount):
        if amount > 0:
            self.__balance += amount

    def withd(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def getblc(self):
        return self.__balance


balc = BankAccount(50000)
print("Main Balance:",balc.getblc())
balc.dipo(5000)
print("Balance:",balc.getblc())
balc.withd(7000)
print("current Balance:",balc.getblc())
        
