#count the number of consonant and vowels in a string ..!
s = input("Enter a random string ..!")
count_vowels = 0
count_consonant = 0
vowels = ["a","e","i","o","u"]
symbols = ["!","@","#","$","%","^","&","*","-","_"]

for i in range(len(s)):
    if s[i].lower() in vowels :
        count_vowels += 1
    elif s[i] == " " or s[i] in symbols:
        continue
    else :
        count_consonant += 1
print("Total number of vowels =",count_vowels)
print("Total number of consonant =",count_consonant)  

"""
s = input("Enter a random string ..! ")
count_vowels = 0
count_consonants = 0
vowels = {'a', 'e', 'i', 'o', 'u'}
symbols = {'!', '@', '#', '$', '%', '^', '&', '*', '-', '_'}

for char in s.lower():
    if char in vowels:
        count_vowels += 1
    elif char.isalpha() and char not in vowels:
        count_consonants += 1
    # ignore spaces and symbols automatically, no else needed

print("Total number of vowels =", count_vowels)
print("Total number of consonants =", count_consonants)
"""