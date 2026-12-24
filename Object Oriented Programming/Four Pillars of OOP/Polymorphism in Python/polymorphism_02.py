#Polymorphism is an Object-Oriented Programming concept that allows the same method or operation to perform different tasks depending on the object.
# Parent class
class Payment:
    def pay(self, amount):
        pass
# Child class 1
class UPI(Payment):
    def pay(self, amount):
        print(f"Rs.{amount} paid using UPI")
# Child class 2
class CreditCard(Payment):
    def pay(self, amount):
        print(f"Rs.{amount} paid using Credit Card")
# Child class 3
class NetBanking(Payment):
    def pay(self, amount):
        print(f"Rs.{amount} paid using Net Banking")
# Creating objects
payment1 = UPI()
payment2 = CreditCard()
payment3 = NetBanking()
# Polymorphism
payment_methods = [payment1, payment2, payment3]
for payment in payment_methods:
    payment.pay(500)
