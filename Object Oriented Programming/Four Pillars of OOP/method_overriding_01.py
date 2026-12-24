class Employee:
    def work(self):
        print("Employee is working")
class Developer(Employee):
    def work(self):
        print("Developer is writing code")
class Tester(Employee):
    def work(self):
        print("Tester is testing applications")
emp = Employee()
dev = Developer()
tester = Tester()
emp.work()
dev.work()
tester.work()

#importent : Python does not support traditional method overloading like Java.
#But we can achieve similar functionality using default arguments, *args, or other techniques.
