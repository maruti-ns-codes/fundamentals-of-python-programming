#Converting "abc" into an integer.
# ValueError Example

try:
    number = int("abc")
    print("Number:", number)

except ValueError:
    print("Error: Please enter a valid number.")
