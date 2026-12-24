# Accessing an index that does not exist.
# IndexError Example

try:
    numbers = [10, 20, 30, 40]

    print(numbers[10])

except IndexError:
    print("Error: List index is out of range.")
