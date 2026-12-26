#Lambda with filter()
#Filter elements based on a condition.
#Example: Get only even numbers.
num = [10,15,20,25]
#result = list(filter(lambda x:x%2!=0, num))
result = list(filter(lambda x:x%2==0, num))

print(result)
