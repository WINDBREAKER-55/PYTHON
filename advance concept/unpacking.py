#Demonstrate unpacking using * and **.
def display_info(name, age, city):
    print(f"Name: {name}, Age: {age}, City: {city}")

# Using * to unpack a list or tuple into function arguments
person_data = ["Alice", 30, "New York"]
display_info(*person_data)

# Unpacking multiple lists into one list
fruits1 = ["apple", "banana"]
fruits2 = ["cherry", "date"]
all_fruits = [*fruits1, *fruits2]
print("All fruits:", all_fruits)

# Using ** to unpack a dictionary into function arguments
person_dict = {"name": "Bob", "age": 25, "city": "San Francisco"}
display_info(**person_dict)

# Merging dictionaries with **
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged_dict = {**dict1, **dict2}
print("Merged dictionary:", merged_dict)
