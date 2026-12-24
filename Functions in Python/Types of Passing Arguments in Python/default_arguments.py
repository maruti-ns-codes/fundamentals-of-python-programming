#Default arguments allow us to assign default values to function parameters. If the caller does not provide a value, Python uses the default.
def register(name, course="Python"):
    print("Student Name:", name)
    print("Course:", course)


register("Venkateshya")
register("Omshivay", "Java")
