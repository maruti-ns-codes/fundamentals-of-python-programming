#Reusable patients records
class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name
patients = [Patient("P101", "Omshivay"), Patient("P102", "Venkateshya")]
for patient in patients:
    print(patient.patient_id, patient.name)
