#Lambda with sorted()
#Sort numbers without modifying the original list.
num = [10,20,30,40,50,60,70,80,90]
result = sorted(num,key=lambda x:x)
print(result)
