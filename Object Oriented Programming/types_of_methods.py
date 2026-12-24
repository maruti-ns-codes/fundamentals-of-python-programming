#Types of Methods in Python
#Instance methods 
#@classmethod
#@staticmethod
class Appointment:
    total = 0
    def __init__(self, patient):
        self.patient = patient
        Appointment.total += 1
    def describe(self):
        return f"Appointment for {self.patient}"
    @classmethod
    def count(cls):
        return cls.total
    @staticmethod
    def valid_slot(hour):
        return 8 <= hour < 18
item = Appointment("OmShivay")
print(item.describe(), Appointment.count(), Appointment.valid_slot(10))
