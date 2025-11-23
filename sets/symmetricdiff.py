#Find symmetric diffrence betwenn two sets 
# symmetric diffrence == A U B - A n B
set1 = {1,2,3,4}
set2 = {2,4,6,8}
union = set1 | set2
inter = set1 & set2
symmetric = union - inter
print("Symmetric diffrece :",symmetric)