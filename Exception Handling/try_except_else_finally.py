# Apart from individual exceptions, learn this important structure.
# Exception Handling Structure

try:
    number = int(input("Enter a number: "))

    result = 100 / number

except ValueError:
    print("Please enter numbers only.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Result:", result)

finally:
    print("Program execution completed.")
