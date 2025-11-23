#Write a function that returns factorial of a number
"""
#using recurssion 
def fact(num):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    if n == 0 or n == 1:
        return 1
    else:
        return num * factorial(n - 1)
"""
def fact(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact*i
    return fact

num = int(input("Enter a number ..!")) 
print(f"Factorial of {num} is {fact(num)}")