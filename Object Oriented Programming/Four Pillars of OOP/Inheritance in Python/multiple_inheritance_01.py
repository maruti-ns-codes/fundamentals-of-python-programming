#One child class inherits from multiple parent classes.
class Patient:
    def patient_info(self):
        return "Patient record available"
 
class ConsentTracker:
    def record_consent(self):
        return "Research consent recorded"
 
class ResearchPatient(Patient, ConsentTracker):
    def enroll(self):
        return "Research enrollment completed"
 
participant = ResearchPatient()
print(participant.patient_info())
print(participant.record_consent())
print(participant.enroll())
