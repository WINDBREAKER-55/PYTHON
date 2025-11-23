#count how many time a number appears in a list
li = [1,2,3,3,4,1,1,2,2,2,5]
count_list = []

for j in range(len(li)):
    if li[j] not in count_list:
        count_list.append(li[j])
        counter = 0 
        for i in range(len(li)):
            if count_list[-1]==li[i]:
                counter += 1
        print(f"{count_list[-1]} is repeated {counter} time")
    

