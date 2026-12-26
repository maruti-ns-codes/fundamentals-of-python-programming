#Lambda with sorted() – Descending order
#Sort employees by salary from highest to lowest.

employees = [
    {"name": "Rahul", "salary": 30000},
    {"name": "Amit", "salary": 50000},
    {"name": "Omshivay", "salary": 40000}
]

result = sorted(
    employees,
    key=lambda emp: emp["salary"],
    reverse=True
)
print(result)
