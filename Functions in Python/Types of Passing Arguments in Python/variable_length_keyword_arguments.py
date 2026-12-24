#Python provides **kwargs to accept multiple keyword arguments.
#Python collects them into a dictionary.
def employee_details(**details):
    for key, value in details.items():
        print(key, ":", value)
employee_details(
    name="Rahul",
    age=25,
    department="IT",
    salary=40000
)
