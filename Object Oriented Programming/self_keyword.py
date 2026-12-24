#Understanding the self Keyword 
#Self points to the particular order being used
class TestOrder:
    def __init__(self, order_id):
        self.order_id = order_id
        self.status = "Requested"
    def show_status(self):
        print(self.order_id, self.status)
TestOrder("T501").show_status()
TestOrder("T502").show_status()
