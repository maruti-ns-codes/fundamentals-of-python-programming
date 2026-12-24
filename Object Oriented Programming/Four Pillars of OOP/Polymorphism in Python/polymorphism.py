#One interface, different lab reports
class BloodReport:
    def generate(self):
        return "Blood test report ready"
class GeneticReport:
    def generate(self):
        return "Genetic test report ready"
reports = [BloodReport(), GeneticReport()]
for report in reports:
    print(report.generate())
