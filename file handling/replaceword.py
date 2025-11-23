#Replace all occurrences of a word in a file.filename = 'example.txt'
old_word = 'apple'
new_word = 'orange'
filename = "file handling/item.txt"

# Read the file content
with open(filename, 'r') as file:
    content = file.read()

# Replace old word with new word
modified_content = content.replace(old_word, new_word)

# Write the modified content back to the file
with open(filename, 'w') as file:
    file.write(modified_content)
