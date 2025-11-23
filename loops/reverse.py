#reverse any number using loops
num = int(input("Enter a number and i'll reverse that number for you ..!"))
num1 = num
reverse = 0
while num>0:
    temp=num%10
    reverse = reverse*10 + temp
    num=num//10

print(f"reverse of {num1} is {reverse}")