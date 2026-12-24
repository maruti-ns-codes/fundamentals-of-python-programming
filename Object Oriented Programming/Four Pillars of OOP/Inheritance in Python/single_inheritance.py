#One child class inherits from one parent class.
class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name
    def display(self):
        return f"{self.patient_id}: {self.name}"
 
class LabPatient(Patient):
    def assign_test(self, test_name):
        return f"{self.name} assigned {test_name}"
 
patient = LabPatient("P101", "OmShivay")
print(patient.display())
print(patient.assign_test("CBC"))
