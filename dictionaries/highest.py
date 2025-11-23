#find the key with the highest value
_dict = {1: 'hatim', 2: 'taher', 3: 'abbas'}
max =  next(iter(_dict))

for key in _dict:
    if key > max:
        max=key
print("The highest value in key is",max)
"""
The line next(iter(_dict)) works as follows:

iter(_dict) creates an iterator over the dictionary's keys, not its values. In Python, when you 
iterate directly over a dictionary, you are actually iterating over its keys by default.

next(iterator) gives you the first item produced by that iterator, which, for a dictionary, is 
the first key (as per insertion order in Python 3.7+).

So, max_key = next(iter(_dict)) stores the first key from _dict into the variable max_key, not 
a value.

If you want to get the first value, you could use next(iter(_dict.values())). If you want both 
key and value, use next(iter(_dict.items())).
"""