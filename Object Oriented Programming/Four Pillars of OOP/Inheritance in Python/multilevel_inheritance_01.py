#Python uses MRO in both multiple inheritance and multilevel inheritance. It determines the order in which Python searches for methods and attributes.
class Person:
    def __init__(self, name):
        self.name = name
 
class Patient(Person):
    def register(self):
        return f"{self.name} registered"
 
class Inpatient(Patient):
    def admit(self, room):
        return f"{self.name} admitted to {room}"
 
patient = Inpatient("OmSai")
print(patient.register())
print(patient.admit("Ward-12"))
