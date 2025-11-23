#Generate random numbers using random module.
import random

# Generate a random integer between 1 and 10 (inclusive)
random_int = random.randint(1, 10)
print(f"Random integer between 1 and 10: {random_int}")

# Generate a random floating-point number between 0 and 1
random_float = random.random()
print(f"Random float between 0 and 1: {random_float}")

# Generate a random floating-point number between 1.5 and 5.5
random_uniform = random.uniform(1.5, 5.5)
print(f"Random float between 1.5 and 5.5: {random_uniform}")

# Select a random element from a list
fruits = ["apple", "banana", "orange", "kiwi"]
random_fruit = random.choice(fruits)
print(f"Random fruit selected: {random_fruit}")

# Shuffle a list in place
deck_of_cards = ["Ace", "2", "3", "4", "5", "6"]
random.shuffle(deck_of_cards)
print(f"Shuffled deck: {deck_of_cards}")
