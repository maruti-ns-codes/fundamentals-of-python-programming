class TestOrder:
    def turnaround_days(self):
        return 2
class GeneticTestOrder(TestOrder):
    def turnaround_days(self):
        return 14
print(TestOrder().turnaround_days())
print(GeneticTestOrder().turnaround_days())


#importent : Python does not support traditional method overloading like Java.
#But we can achieve similar functionality using default arguments, *args, or other techniques.
