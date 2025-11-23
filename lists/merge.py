#Merge two list in python element wise
"""li_num = [1,2,3]
li_name = ["tanaka","kageyama","hinata"]
merge=[]

for i in range(min(len(li_name),len(li_num))):
    merge.append(str(li_num[i])+str(li_name[i]))
"""
#if the lists are uneven then :
"""li_num = [1,2,3]
li_name = ["tanaka","kageyama","hinata","daichi"]
merge=[]
for i in range(max(len(li_name),len(li_num))):
    if li_num[i] != None and li_name[i] != None:
        merge.append(str(li_num[i])+str(li_name[i]))
    elif li_num[i] == None :
        merge.append(str(li_name[i]))
    else :
        merge.append(str(li_num[i]))


print("The merged list is",merge)"""
#this code gives out of range error 

# this is the perfect code 
from itertools import zip_longest

li_num = [1, 2, 3]
li_name = ["tanaka", "kageyama", "hinata", "daichi"]
merge = []

for num, name in zip_longest(li_num, li_name, fillvalue=None):
    if num is not None and name is not None:
        merge.append(str(num) + str(name))
    elif num is None:
        merge.append(str(name))
    else:
        merge.append(str(num))

print("The merged list is", merge)
