#Important point for students
#A set does not support indexing or slicing because it is an unordered collection. We use loops to access its elements.

#we can access set elements using a for loop or check whether an element exists using the in operator.
setA = {10,20,30,40}
for i in setA:
    print("i=",i)

setA = {10,20,30,40}
print(10 in setA)

setA = {10,20,30,40}
SetasList = list(setA)
print("SetasList", SetasList)
print(SetasList[1])
print(type(SetasList))
