#Lambda with max()
employees = [
    {"name": "Rahul", "salary": 30000},
    {"name": "Amit", "salary": 50000},
    {"name": "Omshivay", "salary": 40000}
]

result_max = max(employees, key=lambda emp: emp["salary"])
result_min = min(employees, key=lambda emp: emp["salary"])
print(result_max)
print(result_min)
