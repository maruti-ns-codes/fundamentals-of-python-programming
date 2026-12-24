# ## Introduction to Tuples

# Lists are changeable, whereas Tuples are not changeable.
# In technical terms, Tuples are immutable.
weekday = ("Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday")
workingDay = ("Monday","Tuesday","Wednesday","Thursday","Friday")
print(weekday[0])
print(weekday[-1])
#list Muable
marks[6] = 100
print(marks)
marks[6] = "best"
print(marks)
#tupple imutable
#workingDay[5] = 'Friday'
print(workingDay)
#One thing to remember is that if a Tuple contains a mutable object, such as a List, that inner object can still be modified.

#One thing to remember is that if a Tuple contains a mutable object, such as a List, that inner object can still be modified.
workingDay = ("Monday","Tuesday","Wednesday","Thursday","Friday",['Saturday','Nextdat'])
print(workingDay)

print(workingDay[5])

print(workingDay[5][1])

workingDay[5][1] = "Sunday"
print(workingDay)

workingDay[5].append("Nestday")
print(workingDay)
#workingDay[3] = "Sunday"
#print(workingDay)
