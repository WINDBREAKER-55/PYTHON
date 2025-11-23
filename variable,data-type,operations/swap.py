a=10
b=20
c= None 

print("Before swap")
print("a=",a)
print("b=",b)

"""option 1:
c=a
a=b
b=c
option 2:
a= a+b 
b=a-b 
a=a-b
option 3: Python syntax ; only possible with python 
a,b=b,a
option 4: Xor operation 
a=a^b
b=a^b
a=a^b
""" 
def swap(a,b):
    return b,a

a,b=swap(a,b)

print("After swap")
print("a=",a)
print("b=",b)