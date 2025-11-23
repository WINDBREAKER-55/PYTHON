#Use map(), filter(), and reduce() with examples
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Use map() to square each number
squares = list(map(lambda x: x ** 2, numbers))
print("Squares:", squares)

# Use filter() to select only even squares
even_squares = list(filter(lambda x: x % 2 == 0, squares))
print("Even squares:", even_squares)

# Use reduce() to find the sum of even squares
sum_even_squares = reduce(lambda x, y: x + y, even_squares)
print("Sum of even squares:", sum_even_squares)
