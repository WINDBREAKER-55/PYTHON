#Take a sentence and print every different word in a new line
s= input("Enter a sentence ,Write something long to have fun ..!")
new_s="\n"

for char in s:
    if char == " ":
        new_s+="\n"
    else:
        new_s+=char
print("Here you go every word in different line :",new_s)