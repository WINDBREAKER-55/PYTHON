#find out how many substrings are there in a string 
main_string = "helloHelloohello"
sub_string = "hello" 
#using count function 
count = main_string.count(sub_string)
print("The number of times substring is repeated in mainstring is :",count)

"""
--> For counting overlaping strings.

def count_overlapping_substrings(string, substring):
    count = 0
    length = len(substring) # length = 3
    for i in range(len(string) - length + 1): # range(7-3+1) = range(5)
        if string[i:i+length] == substring: # string[0,0+3] = string[0,3]==substring
            count += 1
    return count

s = "ABCDCDC" # length = 0-6 = 7
sub = "CDC" # length = 0-2 = 3
print(count_overlapping_substrings(s, sub))  # Output: 2

"""