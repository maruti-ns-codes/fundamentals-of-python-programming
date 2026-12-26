#Lambda with reduce()
#Perform an operation cumulatively on all elements.
#First import reduce from functools.

from functools import reduce

num = [10,20,30,40]
result = reduce(lambda x, y:x+y, num)

print(result)
