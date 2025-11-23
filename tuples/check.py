#check if an element exist in a tuple
tup = (1,2,3)
print(tup)
num = int(input("Enter a number to find out whether it is present in my tuple or not"))
print("If you guess correctly you get nothing")
if num not in tup:
    print("You suck at guessing and you don't get anything")
else:
    print("wow, you guessed it right..! \nThe element is present in tuple \nBut you still won't get anything")