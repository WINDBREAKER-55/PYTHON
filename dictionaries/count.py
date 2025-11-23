#count how many keys has string values
_dict = {"age":20,"name":"hatim",1:"nothing"}
count = 0 
for keys in _dict:
    if type(keys)==str :
        count+=1
print("The keys have their type as string are :",count)