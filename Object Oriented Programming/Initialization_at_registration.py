#Initialization at registration
# __init__() method is a special initialization method.
class Patient:
    def __init__(self, patient_id, name, age):
        self.patient_id = patient_id
        self.name = name
        self.age = age
patient = Patient("P101", "Omshivay", 32)
print(patient.name, patient.age)
