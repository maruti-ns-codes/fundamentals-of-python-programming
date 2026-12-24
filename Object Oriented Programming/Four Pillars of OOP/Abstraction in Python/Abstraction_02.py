from abc import ABC, abstractmethod
# Abstract class
class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass

# Real ATM implementation
class BankATM(ATM):

    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin

    def withdraw(self, amount):
        entered_pin = input("Enter your ATM PIN: ")

        if entered_pin != self.__pin:
            print("Invalid PIN!")
            return

        if amount <= 0:
            print("Invalid withdrawal amount!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount

        print("Please collect your cash.")
        print("Remaining Balance:", self.__balance)


# Creating ATM object
atm = BankATM(10000, "1234")

# Withdrawing money
atm.withdraw(2000)
