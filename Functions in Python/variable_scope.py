# Variable scope determines where a variable can be accessed in a program.
# There are two important concepts for beginners: local and global variables.
# Variable Scope

# Global Variable
name = "Maruti"


def display():
    # Local Variable
    age = 25

    print("Name:", name)
    print("Age:", age)


display()

print("Global Name:", name)
