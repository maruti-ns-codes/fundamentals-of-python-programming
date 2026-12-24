#Abstraction means hiding unnecessary implementation details and exposing only the essential functionality.
from abc import ABC, abstractmethod
class LabWorkflow(ABC):
    @abstractmethod
    def process(self):
        pass
class BloodTestWorkflow(LabWorkflow):
    def process(self):
        return "Blood test order processed"
workflow = BloodTestWorkflow()
print(workflow.process())
