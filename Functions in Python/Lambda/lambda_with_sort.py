#Lambda with sort()
#Sort employee records based on ID.
empdata = [
    {"id": 3, "name": "Omshivay"},
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Amit"}
]

empdata.sort(key=lambda item:item["name"])
print(empdata)
