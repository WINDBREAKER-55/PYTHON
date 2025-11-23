num1=int(input("Enter 1st Number"))
num2=int(input("Enter 2nd Number"))
num3=int(input("Enter 3rd Number"))
max = None

"""if num1>num2 and num3:
    print(f"{num1} is the largest number ")
elif num2>num3 and num1:
    print(f"{num2} is the largest number ")
elif num3>num1 and num2:
    print(f"{num3} is the largest number ")
else :
    print("All number are equal ")"""

if num1 > num2 :
    max = num1
else :
    max = num2
if num3>max:
    max= num3

print("The largest number is ",max)