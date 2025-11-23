#count the number of digits in an integer 
num = int(input("Enter a number and i will tell you how many digits it contains "))
num1 =num
count = 0
while num>0:
    num = num//10
    count += 1
print(f"Digit in {num1} is {count}")