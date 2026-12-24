# One child class inherits from multiple parent classes.
class Father:
    def skill(self):
        print("He is the most leading role in family")
class Mother:
    def hobbies(self):
        print("He is the home minister of family")
        
class Child(Father,Mother):
    #pass
    def study(self):
        print("My role is study and help family")

miltiLInherObj = Child()
miltiLInherObj.skill()
miltiLInherObj.hobbies()
miltiLInherObj.study()
