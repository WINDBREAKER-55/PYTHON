#Find common elements between 2 lists 

li_1 = [1,2,3,4,5,6,6,3,9]
li_2 = [6,7,3,8,1,2,9,9,9]
common_list =[]

for i in range(len(li_1)):
    for j in range(len(li_2)):
        if li_1[i] == li_2[j] and li_1[i] not in common_list:
            common_list.append(li_1[i])
            break
print("Common element in both the list is:",common_list)
