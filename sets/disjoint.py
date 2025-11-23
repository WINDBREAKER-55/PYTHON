# check whether two sets are disjoint or not 
set1 = {1,2}
set2 = {3,4}
# if there are common elements in a set then that set wouldn't be considered as a disjoint set
# for a set to be disjoint no element should be common in them

if set1.isdisjoint(set2):
    print("Yes both the sets are disjoint ")
else:
    print("sets are not disjoint")