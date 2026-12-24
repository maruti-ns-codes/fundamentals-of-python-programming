# Reads one line at a time.
file = open("student.txt", "r", encoding="utf-8")
print(file.readline())
print(file.readline())
file.close()
