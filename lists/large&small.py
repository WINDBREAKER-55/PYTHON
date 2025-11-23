#Find the largest and smallest number in the list 
li = [2,5,1,565,7,765,90,5434,1,4]
max=li[0]
min=li[0]
for i in range(len(li)):
    if li[i]>max:
        max=li[i]
    if li[i]<min:
        min=li[i]
print("The larger number in the list is",max)
print("The smallest number in the list is",min)
        