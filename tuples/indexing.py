#Create a tuple and access there elements using indexing

tup = (1,2,2,3,4,5,6,9,98)
print(tup)
index = int(input("Enter the index of tuple you want to access..!"))
for i in range(len(tup)):
    if index > len(tup) or index<=0:
        print("baka , range is out of bound")
        break
    if index-1 == i:
        print(f"On index {index} the element present is {tup[i]}")
