#count lines , words and character in a file
def count(filename):
    lines = 0
    words = 0
    characters = 0
    with open(filename,'r') as file:
        for line in file:
            lines +=1
            words += len(line.split())
            characters += len(line)
        return lines , words , characters

filename = 'file handling/example.txt'
lines,words,characters=count(filename)
print(f"Total lines in the file is {lines}")
print(f"Total words in the file is {words}")
print(f"Total characters in the file is {characters}")

"""
def count_file_stats(filename):
    lines = 0
    words = 0
    characters = 0
    
    with open(filename, 'r') as file:
        for line in file:
            lines += 1
            words += len(line.split())
            characters += len(line)
    
    return lines, words, characters

# Usage example
filename = 'example.txt'
line_count, word_count, char_count = count_file_stats(filename)
print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")

"""
