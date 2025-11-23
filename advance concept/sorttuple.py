#Sort a list of tuples by the second element.
data = [(1, 3), (4, 1), (2, 2), (5, 0)]

# Using sorted() to get a new sorted list
sorted_list = sorted(data, key=lambda x: x[1])
print(sorted_list)  # Output: [(5, 0), (4, 1), (2, 2), (1, 3)]

# Using list.sort() to sort in-place
data.sort(key=lambda x: x[1])
print(data)  # Output: [(5, 0), (4, 1), (2, 2), (1, 3)]
