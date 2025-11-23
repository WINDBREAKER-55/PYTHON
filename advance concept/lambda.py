#Lambda function for addition, even check, etc.
# Lambda function for addition of two numbers
add = lambda x, y: x + y
print(add(5, 3))  # Output: 8

# Lambda function to check if a number is even (returns True/False)
is_even = lambda x: x % 2 == 0
print(is_even(4))  # Output: True
print(is_even(7))  # Output: False

# Lambda for squaring a number
square = lambda x: x ** 2
print(square(6))  # Output: 36

# Lambda to multiply three numbers
multiply = lambda x, y, z: x * y * z
print(multiply(2, 3, 4))  # Output: 24
