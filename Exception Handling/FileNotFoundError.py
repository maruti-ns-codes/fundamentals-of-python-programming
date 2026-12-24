# Opening a file that is missing.
# FileNotFoundError Example

try:
    file = open("missing.txt", "r")

    content = file.read()
    print(content)

    file.close()

except FileNotFoundError:
    print("Error: File does not exist.")
