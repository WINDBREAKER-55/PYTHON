#Replace all the spaces with underscores 
s = input("Enter a string..!")
new_s=""
for char in s :
    if char == " ":
        new_s += "_"
    else :
        new_s +=char

print("Updated string with no spaces :",new_s)
