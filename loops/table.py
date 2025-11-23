#generate a multiplication table of any number given 
num = int(input("Enter a number to get its multiplication table "))

for i in range(1,11):
    print(f"{num} X {i} = {num*i}")