# Python provides different ways to import modules.

# Method 1: Import complete module
import math
print("Square Root:", math.sqrt(64))

# Method 2: Import specific function
from math import factorial
print("Factorial:", factorial(5))

# Method 3: Import with an alias
import random as r
print("Random Number:", r.randint(1, 100))

# Method 4: Import multiple functions
from math import sqrt, pow
print("Square Root:", sqrt(81))
print("Power:", pow(2, 4))
