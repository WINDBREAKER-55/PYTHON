#reverse a string manually without using slicing
word=input("Enter a word ..!")
rev = ""
lent = len(word)-1
for i in range(len(word)-1,-1,-1):
    rev += word[i]

print("The reverse string is :",rev)

slice_rev = word[::-1]

print("The reverse string using slicing is :",slice_rev)