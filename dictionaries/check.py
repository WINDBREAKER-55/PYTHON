#check if a key exist in the dictionary or not ?
_dict = {1:"hatim","2":"kabir",3:"himesh"}
available = input("Enter the key to find its value")
if available in _dict :
    print("Key is available ")
elif int(available) in _dict:
        print("key is available ")
else:
    print("key is not available ")   