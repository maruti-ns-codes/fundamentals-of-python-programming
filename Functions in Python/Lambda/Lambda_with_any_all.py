#Lambda with any() and all()
#Check if any condition is true
#Check if all conditions are true
marks = [80, 90, 45, 95]

result_any = any(map(lambda x:x>100, marks))
print(result_any)
reuslt_all = all(map(lambda x:x>10, marks))
print(reuslt_all)
