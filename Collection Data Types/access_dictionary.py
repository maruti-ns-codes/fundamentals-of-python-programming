#Access the dictionary using its index
empdata_1 = [{
    "id": 12345,
    "name": "Omshivay"
}]

for key, value in empdata_1[0].items():
    print(key)
    print(value)

empdata = [{"id": 12345, "name": "Omshivay"},
           {"id": 12346, "name": "Rahul"},
           {"id": 12347, "name": "Amit"}]
for emps in empdata:
    for key,value in emps.items():
        print(key,":",value)
