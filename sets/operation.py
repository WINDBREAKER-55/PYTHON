#Find union , intersection and difference of two sets
_set = {1,2}
_set1 = {2,3,4}
#union = _set.union(_set1)
union = _set | _set1
#intersection = _set.intersection(_set1)
intersection = _set & _set1
#diff = _set.difference(_set1)
diff = _set - _set1
print("union of 2 sets =",union)
print("intersection of 2 sets =",intersection)
print("difference of set1 to set2 =",diff)