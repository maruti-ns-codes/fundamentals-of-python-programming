# working with pillars together
class TestOrder:
    def __init__(self, order_id):
        self.__order_id = order_id
    def summary(self):
        return f"Order {self.__order_id}"
class GeneticTestOrder(TestOrder):
    def summary(self):
        return super().summary() + " - Genetics"
print(GeneticTestOrder("T501").summary())
