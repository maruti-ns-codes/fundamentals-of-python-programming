#Python allows developers to generate exceptions explicitly using the raise keyword.

age = int(input("Enter your age: "))
 
if age < 18:
raise ValueError("Age must be 18 or above")
print("You are eligible")

#Output:
#ValueError: Age must be 18 or above
