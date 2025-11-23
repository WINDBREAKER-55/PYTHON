#checking whether the letter is a vowel or a consonant
letter = input("Enter a letter ..!")
v=["a","e","i","o","u"]
if len(letter) == 1 and letter.isalpha():
    if letter.lower() in v:
        print("Letter is a vowel ")
    else:
        print("Letter is a consonant ")
else:
    print("Enter a letter only ")