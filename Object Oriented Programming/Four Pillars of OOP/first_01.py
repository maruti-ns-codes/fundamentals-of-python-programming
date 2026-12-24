#Protecting patient contact information
#Encapsulation in Python
class PatientRecord:
    def __init__(self, phone):
        self.__phone = phone
    def update_phone(self, phone):
        if len(phone) != 10 or not phone.isdigit():
            raise ValueError("Phone must contain 10 digits")
        self.__phone = phone
    def masked_phone(self):
        return "******" + self.__phone[-4:]
record = PatientRecord("9876543210")
print(record.masked_phone())
