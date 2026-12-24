#data and behavior
#The Patient class stores an ID and name, while display is the behavior. 
class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name
    def display(self):
        print(f"{self.patient_id}: {self.name}")
Patient("P101", "Omshivay").display()
