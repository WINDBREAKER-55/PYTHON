#create a function that accepts keyword argument
def discription(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

discription(one = "hatim",two = "himesh")