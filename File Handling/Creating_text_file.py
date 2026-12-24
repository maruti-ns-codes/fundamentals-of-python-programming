# Creating a Text File
file = open("student.txt", "w", encoding="utf-8")
file.write("Welcome to Python Programming\n")
file.write("Today we are learning File Handling\n")
file.write("Python is easy to learn")
file.close()
print("File created successfully")
