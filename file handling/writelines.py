#Write a list of items into a file (one per line).
items = ["apple","banana","chiku","dragon-fruit","elderberry"]
with open('file handling/item.txt','w') as file:
    lines = [item + "\n" for item in items]
    file.writelines(lines)

#simple way to do this
"""
items = ['apple', 'banana', 'cherry', 'date']

with open('fruits.txt', 'w') as file:
    for item in items:
        file.write(item + '\n')
"""