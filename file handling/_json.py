#Store and read dictionary data using json module 
import json
data = {1:"hatim",2:"jabir"}
with open('file handling/data.json','w')as file:
    json.dump(data,file,indent=4)

with open('file handling/data.json','r')as file:
    print(json.load(file))
