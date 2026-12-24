class TestOrder:
    def __init__(self, order_id):
        self.order_id = order_id
    def track(self):
        return f"Tracking {self.order_id}"
class GeneticTestOrder(TestOrder):
    def request_counseling(self):
        return "Counseling requested"
order = GeneticTestOrder("G100")
print(order.track())
print(order.request_counseling())
