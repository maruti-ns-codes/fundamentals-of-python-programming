# Reading Data from a File
file = open("student.txt", "r", encoding="utf-8")
content = file.read()
print(content)
file.close()

#file = open("student.txt", "r", encoding="utf-8")
#print(file.read())
#file.close()

