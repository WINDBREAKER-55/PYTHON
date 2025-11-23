#remove all blank lines from a file
with open('file handling/copy.txt','r') as file:
    content = file.readlines()
    print(content)
    for char in content :
        if char == "\n":
            content.remove(char)
    print(content)
    with open('file handling/copy.txt','w') as file:
        file.writelines(content)

"""
To remove all blank lines from a file, you can read the file line by line, filter out lines that are empty or contain only whitespace, and write the non-blank lines back to the file (or into a new file).

### Example: Removing blank lines from a file

```python
input_file = 'example.txt'
output_file = 'example_no_blanks.txt'

with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
    for line in infile:
        if line.strip():  # Checks if line is not empty or whitespace
            outfile.write(line)
```

### Explanation:
- `line.strip()` removes all leading/trailing whitespace; if the result is an empty string, the line is blank.
- Only non-blank lines are written to `output_file`.
- This approach preserves the content while removing blank lines efficiently.

If you want to modify the same file in place, you can overwrite the original file by writing to a temporary file and then renaming it.

Would you like an example for in-place modification?
"""