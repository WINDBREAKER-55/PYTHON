#find a factorial of a number using loops
num=int(input("Enter a number to know its factorial  "))
fact=1
for i in range(1,num+1):
    fact = fact*i
print(f"Factorial of {num} is {fact}")
