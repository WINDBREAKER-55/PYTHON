#count how many times an element is repeated in a tuple 
tup = (1,2,2,2,3,2,3,1,1,1)
count_tup=[]

for i in range(len(tup)):
    if tup[i] not in count_tup:
        count_tup.append(tup[i])
        counter = 0 
        for j in range(len(tup)):
            if count_tup[-1]==tup[j]:
                counter += 1
        print(f"{count_tup[-1]} is repeated {counter} times")