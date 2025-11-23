#create a dictionary from two seperate lists
key_list = [1,2,3]
value_list = ["hatim","taher","abbas"]
_dict ={}

for i in range(max(len(key_list),len(value_list))):
    _dict[key_list[i]]=value_list[i]
print(_dict)
"""
If the two lists (keys and values) have different sizes, using zip() to combine them into a
dictionary will only pair elements up to the length of the shorter list. The extra elements in
the longer list are ignored.

### Example

```python
keys = ['a', 'b', 'c', 'd']
values = [1, 2, 3]
my_dict = dict(zip(keys, values))
print(my_dict)
# Output: {'a': 1, 'b': 2, 'c': 3}
```

- In this case, 'd' is ignored since there is no corresponding value.

### Safe Handling Techniques

- If you want to avoid silently dropping data, you should:
  - **Check the lengths beforehand:**

    ```python
    if len(keys) != len(values):
        print("Warning: Key and value lists are not the same length!")
    my_dict = dict(zip(keys, values))
    ```

  - **Fill missing values with a default (`None` or otherwise):**

    ```python
    from itertools import zip_longest

    from itertools import zip_longest
    keys = ['a', 'b', 'c', 'd']
    values = [1, 2, 3]
    my_dict = dict(zip_longest(keys, values))
    print(my_dict)
    # Output: {'a': 1, 'b': 2, 'c': 3, 'd': None}
    ```

    You can also specify another fill value:

    ```python
    my_dict = dict(zip_longest(keys, values, fillvalue="DEFAULT"))
    ```

Always check the list sizes if you want to catch or handle mismatches explicitly, as zip() alone
does not warn you about length differences .
"""