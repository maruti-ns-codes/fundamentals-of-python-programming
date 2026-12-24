#Private members are indicated by a double underscore (__) before the variable or method name.
#Python uses a mechanism called Name Mangling to make direct access more difficult.
class Bank:
    def __init__(self):
        self.__balance = 50000

    def display_balance(self):
        print("Account Balance:", self.__balance)


# Creating object
b = Bank()

# Accessing private variable through public method
b.display_balance()

# Direct access
# print(b.__balance)  # This causes AttributeError
