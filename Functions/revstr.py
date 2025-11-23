#write a function which reverse a string 
def rev(val):
    rev = val[::-1]
    return rev
val = input("Enter a string ..!")
print("reverse of that string is ",rev(val))