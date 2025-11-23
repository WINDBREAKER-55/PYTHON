#Remove dublicates from a list 
li = [1,2,3,3,4,1,1,2,2,2,5]
temp = []
for i in range(len(li)):
    if li[i] not in temp:
        temp.append(li[i])
li = temp
del temp
print("Updated list with no dublicates \n",li)
