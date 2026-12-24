#Using super for inpatient admission super() 
class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name
class Inpatient(Patient):
    def __init__(self, patient_id, name, room):
         super().__init__(patient_id,name)
         self.room = room
supperObj = Inpatient("P01","Omshivay","Ward-10")
print("Patient Id:",supperObj.patient_id, ", Patient Name:", supperObj.name,"and Room:", supperObj.room)

