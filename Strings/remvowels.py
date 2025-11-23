#Remove all the vowels from the string 
s = input("Enter a string and i'll remove all the vowels in it ..! , just for fun you know")
li = ["a","e","i","o","u"]
new_s=""
for char in s :
    if char in li :
        new_s+=""
    else :
        new_s+=char
print("The new string without any vowels is :",new_s)