#copy content from one file to another 
with open('file handling/example.txt','r') as file:
    content = file.read()
    with open('file handling/copy.txt','w') as file:
        file.write(content)
"""
# better approach 


Your approach to copying content from one file to another is functional and clear, but it can be made more concise by reducing nesting and using context managers effectively. Here's a more streamlined version:

### More precise and efficient way:

```python
with open('file handling/example.txt', 'r') as source, open('file handling/copy.txt', 'w') as destination:
    destination.write(source.read())
```

### Explanation:
- Combines both `open()` statements into a single line using a **tuple** of context managers, which is supported in Python.
- Reads the entire content from `'example.txt'` and writes it directly to `'copy.txt'` in one operation.
- The code is cleaner, more compact, and reduces redundancy.

### Additional notes:
- If the file is large, consider copying in chunks, but for most text files, `read()` and `write()` together work efficiently.

Would you like to know about chunked copying for very large files?


"""
"""
#copying file in chunk for better memory management


To copy a large file in chunks rather than reading it all at once, you can read and write the file data in fixed-size blocks. This approach reduces memory usage and is suitable for large files.

### Example: Copying a file in chunks

```python
chunk_size = 1024  # bytes (1 KB, adjust as needed)

with open('file handling/example.txt', 'rb') as source, open('file handling/copy.txt', 'wb') as destination:
    while True:
        chunk = source.read(chunk_size)
        if not chunk:
            break  # End of file reached
        destination.write(chunk)
```

### Explanation:
- Opens files in **binary mode** (`'rb'` and `'wb'`) to copy all types of files (text or binary) correctly.
- Reads the source file in chunks of `chunk_size` bytes (1 KB here).
- Writes each chunk immediately to the destination file.
- Stops when `read()` returns an empty bytes object, indicating end of file.

### Benefit:
- Minimal memory usage regardless of file size.
- Can handle very large files efficiently without loading entire content into memory.

You can adjust `chunk_size` according to your memory and performance needs. This method is robust for all file types and sizes.
"""