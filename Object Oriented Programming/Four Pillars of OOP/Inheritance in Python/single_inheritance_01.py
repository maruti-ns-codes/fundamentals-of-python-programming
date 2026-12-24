#One child class inherits from one parent class.
class Animal:
    #def __init__(self, name):
     #   self.name = name
    def eat(self):
        #print("This animal is name", self.name)
        print("This animal name is dog")
class Dog(Animal):
    def bark(self):
        print("This animal barks")
animalObj = Dog()
animalObj.eat()
animalObj.bark()
