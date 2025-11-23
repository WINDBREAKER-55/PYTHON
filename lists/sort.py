#Sort a list without using any in-built function 

li = [1,4,2,7,8,98,4,3,4,2,46]
print("list before sorting :",li)
for i in range(len(li)):
    for j in range(len(li)-i-1):
        if li[j]>li[j+1]:
            """old syntax
            temp = li[j]
            li[j]=li[j+1]
            li[j+1]=temp"""
            li[j],li[j+1]=li[j+1],li[j]

print("Sorted list :",li)