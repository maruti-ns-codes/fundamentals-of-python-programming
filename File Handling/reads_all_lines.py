# Reads all lines and returns a list.
file = open("student.txt", "r", encoding="utf-8")
lines = file.readlines()
print(lines)
file.close()
