# Append mode allows us to add new content without deleting existing data.
file = open("student.txt", "a", encoding="utf-8")
file.write("\nThis is a new line")
file.write("\nLearning Python is interesting")
file.close()
print("Data appended successfully")
