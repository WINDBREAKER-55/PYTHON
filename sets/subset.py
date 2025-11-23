#check whether a set is a subset of the other or not 
_set = {1,2,3,4,5}
_sub = {1,2}
if _sub <= _set :
    print(f"{_sub} is a subset of {_set}")
else :
    print("No it is not a subset of A")
"""
To check if one set is a subset of another in Python, you can use the `issubset()` method or the `<=` operator.

### Using `issubset()` method
This method returns `True` if all elements of the first set are present in the second set.

```python
A = {1, 2, 3}
B = {1, 2, 3, 4, 5}

print(A.issubset(B))  # Output: True
print(B.issubset(A))  # Output: False
```

### Using `<=` operator
This is a shorthand to check subset relation and behaves like `issubset()`.

```python
print(A <= B)  # True
print(B <= A)  # False
```

### Notes
- An empty set is considered a subset of any set.
- The `issubset()` method can take any iterable as an argument, not just a set.
- For checking a proper subset (i.e., subset but not equal), use `<` operator.

These methods are efficient and idiomatic ways to test subset relationships in Python sets.[2][3][4][5][7][8]

[1](https://stackoverflow.com/questions/16579085/how-can-i-verify-if-one-list-is-a-subset-of-another)
[2](https://www.w3schools.com/python/ref_set_issubset.asp)
[3](https://www.programiz.com/python-programming/methods/set/issubset)
[4](https://www.geeksforgeeks.org/python/python-set-issubset-method/)
[5](https://www.geeksforgeeks.org/python/python-check-if-one-list-is-subset-of-other/)
[6](https://docs.vultr.com/python/standard-library/set/issubset)
[7](https://labex.io/tutorials/python-how-to-check-if-a-set-is-a-subset-of-another-set-in-python-559563)
[8](https://www.educative.io/answers/how-to-determine-if-a-set-is-a-subset-of-another-set-in-python)
[9](https://docs.python.org/3.5/library/stdtypes.html)
[10](https://realpython.com/python-sets/)
"""