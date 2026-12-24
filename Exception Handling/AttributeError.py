# Trying to use the append() method on an integer.
# AttributeError Example

try:
    number = 10

    number.append(5)

except AttributeError:
    print("Error: Integer has no append() method.")
