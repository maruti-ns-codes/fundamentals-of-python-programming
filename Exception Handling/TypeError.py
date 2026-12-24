#Adding a string and an integer.

# TypeError Example

try:
    a = "10"
    b = 5

    result = a + b
    print("Result:", result)

except TypeError:
    print("Error: Cannot add string and integer directly.")
