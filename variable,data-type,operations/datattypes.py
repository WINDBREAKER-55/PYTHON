#create variables of different data types and print their types
#Numeric types
integers=1
floats=2.1
complexs=3+4j
#Sequence type
lists=[1,2,2,3]
tuples=(1,2,3,4)
strings="Hatim Dhankot!"
#Mapping type
dicts={"roll":1,"name":"tim"}
#set type
sets={1,2,3}
frozensets=frozenset({4,5,6})
#boolean type
bools= True
#binary type
bytes_val=b"python"
bytearray_val=bytearray(5)
memoryview_val=memoryview(bytearray_val)
#none type
none_val = None

#list of all data type:
data_list=[integers,floats,complexs,strings,lists,tuples,dicts,sets,frozensets,bools,bytes_val,bytearray_val,memoryview_val,none_val]

for n in data_list:
    print(f"value:{n},type:{type(n)}")
