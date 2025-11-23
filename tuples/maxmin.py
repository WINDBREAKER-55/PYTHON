#Find maximum and minimum value in the tuple
tup = (1,2,3,4)
max = tup[0]
min = tup[0]
for i in range(len(tup)):
    if tup[i]>max:
        max = tup[i]
    if tup[i]<min:
        min = tup[i]
print("The largest value in tuple is :",max)
print("The smallest value in tuple is :",min)