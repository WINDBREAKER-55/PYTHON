#check whether a string contains only digits or not ..! 
s = input("Enter a string ..!")
li = ["0","1","2","3","4","5","6","7","8","9"]

def onlydigits(s):
    for char in s:
        if char not in li:
            return False
    return True

if onlydigits(s):
    print("There are only digits in the string")
else:
    print("This string does not contain only digits")