# A List is one of the most commonly used data structures in Python.
# One important thing to remember is that Lists are ordered and changeable.
# This changeable property is also called Mutable.
varList = ["mango","banana","orenge","apple"]
print(varList[0])
print(varList[-1])
#varList[0]="Sample"
varList.append("fruites")
print(varList)
varList.insert(4,'best')
print(varList)
varList.remove("best")
print(varList)
varList.pop(0)
print(varList)

for vari in varList:
    print(vari)
