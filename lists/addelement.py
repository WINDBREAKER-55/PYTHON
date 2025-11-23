# Add an element anywhere in the list 
"""li=[1,2,3]
print(li)
newli=[]
num = int(input("Enter the number you want to insert in the list "))
pos = int(input("Enter the position of the number in the list "))

for i in range(len(li)) :
    if i == pos :
        newli.append(num)
    else:
        newli.append(li[i])
    
print("The new list ",newli)"""
li = [1, 2, 3]
print("Original list:", li)

newli = []
num = int(input("Enter the number you want to insert in the list: "))
pos = int(input("Enter the position of the number in the list (0-based index): "))

for i in range(len(li) + 1):
    if i == pos:
        newli.append(num)
    if i < len(li):
        newli.append(li[i])

print("The new list:", newli)
