#read a file line by line using loop
with open('file handling/example.txt','r') as file:
    for line in file:
        print(line , end = "")