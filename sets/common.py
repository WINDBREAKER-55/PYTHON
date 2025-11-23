#Find common letter from two different words
word1 = input("Enter a word ..!")
word2 = input("Enter another word ..!")
set1 = set()
set2 = set()
for char in word1:
    set1.add(char)
for char in word2:
    set2.add(char)
print("set one",set1)
print("set two",set2)
common = set1.intersection(set2)
print("common letters from both the set is",common)