#Set Operations
#Let's understand three important operations:
#    1. Union 
#    2. Intersection 
#    3. Difference 
setA = {10,20,30,40}
setB = {20,40,60,80}
setC = {"hello","test","name","jago"}
print(setA.union(setB).union(setC))
print(setA.intersection(setB))
print(setA.difference(setB))
print("-----------------------------------")
print(setA|setB)
print(setA&setB)
print(setB&setA)
print(setA-setB)
print(setB-setA)
