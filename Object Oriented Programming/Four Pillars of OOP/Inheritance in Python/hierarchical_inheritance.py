class TestOrder:
    def __init__(self, order_id):
        self.order_id = order_id
    def track(self):
        return f"Tracking order {self.order_id}"
 
class BloodTestOrder(TestOrder):
    def specimen(self):
        return "Blood sample required"
 
class GeneticTestOrder(TestOrder):
    def specimen(self):
        return "Specimen requirements reviewed"
 
blood = BloodTestOrder("B501")
genetic = GeneticTestOrder("G601")
print(blood.track(), "|", blood.specimen())
print(genetic.track(), "|", genetic.specimen())
