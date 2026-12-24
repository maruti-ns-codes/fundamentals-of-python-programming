# Accessing a dictionary key that does not exist.
# KeyError Example

try:
    data = {
        "name": "Maruti",
        "course": "Python"
    }

    print(data["age"])

except KeyError:
    print("Error: Requested key does not exist.")
