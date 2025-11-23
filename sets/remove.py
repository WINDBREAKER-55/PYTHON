#remove elements from the set
_set = {1,2,3}
_set.pop()
print(_set)
"""
There are several methods to remove elements from a set in Python:

1. **remove(element)**  
Removes the specified element. Raises a `KeyError` if the element is not found.  
Example:  
```python
my_set = {1, 2, 3}
my_set.remove(2)
print(my_set)  # Output: {1, 3}
```

2. **discard(element)**  
Removes the specified element if it exists. Does **not** raise an error if the element is missing.  
Example:  
```python
my_set = {1, 2, 3}
my_set.discard(4)  # No error raised
print(my_set)  # Output: {1, 2, 3}
```

3. **pop()**  
Removes and returns an arbitrary element from the set. Raises `KeyError` if the set is empty.  
Example:  
```python
my_set = {1, 2, 3}
removed = my_set.pop()
print(removed)  # Output: some element from the set
print(my_set)
```

4. **clear()**  
Removes all elements from the set, making it empty.  
Example:  
```python
my_set = {1, 2, 3}
my_set.clear()
print(my_set)  # Output: set()
```

5. **difference_update(other_set)** or `-=` operator  
Removes all elements in `other_set` from the original set.  
Example:  
```python
my_set = {1, 2, 3, 4}
my_set.difference_update({2, 3})
print(my_set)  # Output: {1, 4}
```

These methods provide flexibility depending on whether you want to handle missing elements silently, remove specific or arbitrary elements, or clear the entire set.[1][2][3][6][7][8]

[1](https://www.w3schools.com/python/ref_set_remove.asp)
[2](https://www.w3schools.com/python/python_sets_remove.asp)
[3](https://www.geeksforgeeks.org/python/python-remove-items-set/)
[4](https://www.wscubetech.com/resources/python/sets)
[5](https://docs.vultr.com/python/standard-library/set/remove)
[6](https://www.tutorialspoint.com/python/python_remove_set_items.htm)
[7](https://www.programiz.com/python-programming/methods/set/remove)
[8](https://www.codewithharry.com/tutorial/python-add-remove-set-items)
[9](https://stackoverflow.com/questions/9056833/python-remove-set-from-set)
"""