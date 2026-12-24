class TestOrder:
    def turnaround_days(self):
        return 2
class GeneticTestOrder(TestOrder):
    def turnaround_days(self):
        return 14
print(TestOrder().turnaround_days())
print(GeneticTestOrder().turnaround_days())
