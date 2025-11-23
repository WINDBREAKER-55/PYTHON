#create a function that count vowels in a sentence 
def count_vowels(val):
    li = ["a","e","i","o","u"]
    count = 0
    for char in val:
        if char in li:
            count += 1
    return count
val = input("Enter a sentence")
print("Total vowels in a sentence is :",count_vowels(val))