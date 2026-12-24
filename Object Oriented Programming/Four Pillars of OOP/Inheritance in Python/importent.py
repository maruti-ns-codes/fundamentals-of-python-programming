#Single, multilevel and multiple inheritance
class Persion:
    def identify(self):
        return "Persion"
class Patient(Persion):
    def register(self):
        return "This is the self patient"
class InPatient(Patient):
    def admin(self):
        return "This is the Admin"
class PatientTracker:
    def TrackerMeans(self):
        return "Get all details of Patient"
class ResearchPatient(Patient, PatientTracker):
    pass
    def InherType(self):
        return "Example of Single, multilevel and multiple inheritance"

patientObj = Patient()
inpatientObj = InPatient()
researchPatientObj = ResearchPatient()
print(patientObj.identify())
print(inpatientObj.register())
print(inpatientObj.admin())
print(researchPatientObj.TrackerMeans())
print(researchPatientObj.InherType())
