class GrandParents:
    def supperPower(self):
        print("Supper Power genetics")
class Parents(GrandParents):
    def specialPower(self):
        print("Special poer from grands")
class Child(Parents):
    def NormalPower(self):
        print("Normal power improver")

multiPInherObj = Child()
multiPInherObj.supperPower()
multiPInherObj.specialPower()
multiPInherObj.NormalPower()
    
