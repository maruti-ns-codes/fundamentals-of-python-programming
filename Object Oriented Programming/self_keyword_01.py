#self refers to the current object
class Person:
    def __init__(self, name):
        self.name = name
    def introduce(self):
        print("Hello, my name is", self.name)
person1 = Person("OmSai")
person2 = Person("OmShiva")
person1.introduce()
person2.introduce()
