#Write a function which checks whether a number is prime or not
import math as m
#start isprime function
def isprime(num):
    if num == 2:
        return True
    if num <= 1 or num%2 == 0:
        return False
    for i in range(3,int(m.sqrt(num))+1,2):
        if num%i == 0:
            return False    
    return True
#end isprime function 
#input
num = int(input("Enter a number to check if its prime or not ..! "))
#check
if isprime(num):
    print(f"{num} is prime number")
else:
    print(f"{num} is not a prime number")