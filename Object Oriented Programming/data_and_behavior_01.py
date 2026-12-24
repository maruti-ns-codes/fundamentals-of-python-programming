# we can create objects that contain both attributes and methods.
class Car:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color
        self.speed = 0
    def start(self):
        print("Car started")
    def accelerate(self):
        self.speed += 10
        print("Current speed:", self.speed)
    def stop(self):
        self.speed = 0
        print("Car stopped")
# Create a Car object
car1 = Car("Toyota", "Innova", "White")
# Call methods
car1.start()
car1.accelerate()
car1.stop()
