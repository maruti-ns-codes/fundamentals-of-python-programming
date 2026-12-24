#num1 = 10
#num2 = 0
#result = num1 / num2
#print("Result:", result)
#print("Program completed")

try:
    num1 = 10
    num2 = 0
    result = num1 / num2
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero")
    print("Program completed successfully")
