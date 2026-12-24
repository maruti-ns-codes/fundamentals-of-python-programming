#Class versus objects
class Appointment:
    def __init__(self, patient, slot):
        self.patient = patient
        self.slot = slot
first = Appointment("Omshivay", "09:30")
second = Appointment("Venkateshya", "10:00")
print(first.patient, first.slot)
print(second.patient, second.slot)
