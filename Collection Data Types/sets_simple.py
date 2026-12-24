# ### Introduction to Sets

varSet = {"Hello","Test",34}
print(varSet)

varSet.add("next")
print(varSet)

varSet.remove("Test")
print(varSet)

varSet.discard("next")
print(varSet)

varSet.add(32)
varSet.add(34) // Sets duplicate will not allow
print(varSet)
#varSet.discard(34)
print(varSet)
