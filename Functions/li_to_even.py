#Create a function that takes a list and only returns even numbers
def even(_li):
    return [num for num in _li if num%2 == 0]

_li = [1,2,3,4,5,6,7,8]
print("Even number present in the list = ",even(_li))