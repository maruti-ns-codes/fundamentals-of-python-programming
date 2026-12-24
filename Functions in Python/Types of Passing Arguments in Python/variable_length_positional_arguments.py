#Python provides *args to accept multiple positional arguments.
#Python collects them into a tuple.
def total_marks(*marks):
    total = sum(marks)
    print("Total Marks:", total)


total_marks(80, 75, 90)
total_marks(85, 90, 78, 88, 95)
