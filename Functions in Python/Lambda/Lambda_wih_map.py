#Lambda with map()
#Apply an operation to every element.
#Example: Multiply every number by 2.
num = [10,20,30]
#result = map(lambda x:x*2, num)
result = list(map(lambda x:x*2, num))

print(result)
