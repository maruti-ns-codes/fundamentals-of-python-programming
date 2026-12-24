# A lambda function is a small anonymous function created using the lambda keyword.
# Lambda Function
# Lambda functions are useful for short functions that contain a single expression.

addition = lambda a, b: a + b
result = addition(10, 20)
print("Addition:", result)

# Square of a Number
square = lambda number: number * number
print("Square:", square(5))

# Find Maximum Number
maximum = lambda a, b: a if a > b else b
print("Maximum:", maximum(50, 30))
