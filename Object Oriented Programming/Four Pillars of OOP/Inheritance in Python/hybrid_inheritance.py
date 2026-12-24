#Hybrid inheritance is a combination of two or more types of inheritance in a single program. Multiple inheritance Multilevel inheritance
class Person:
    def __init__(self, name):
        self.name = name
 
class Patient(Person):
    def register(self):
        return f"{self.name} registered"
 
class Inpatient(Patient):
    def admit(self):
        return f"{self.name} admitted"
 
class ConsentTracker:
    def consent(self):
        return "Consent documented"
 
class ResearchInpatient(Inpatient, ConsentTracker):
    pass
 
participant = ResearchInpatient("Asha")
print(participant.register())
print(participant.admit())
print(participant.consent())
