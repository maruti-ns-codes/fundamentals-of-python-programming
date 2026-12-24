#Instance Variables and Class Variables
class Patient:
    hospital_name = "City Hospital"
    def __init__(self, name):
        self.name = name
first = Patient("Omsai")
second = Patient("OmShivay")
print(first.name, first.hospital_name)
print(second.name, second.hospital_name)
