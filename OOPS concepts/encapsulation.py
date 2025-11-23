#Demonstrate encapsulation using private variables.
class car :
    def __init__(self,brand,model,year):
        self.__brand=brand #private attribute
        self.__model = model
        self.__year = year
        
    def getbrand(self):
        return self.__brand
    def getmodel(self):
        return self.__model
    def getyear(self):
        return self.__year

    def set_year(self, year):
        if year > 1885:  # Simple validation: the first car was invented around 1886
            self.__year = year
        else:
            print("Invalid year!")

    def display_info(self):
        print(f"Car: {self.__brand} {self.__model}, Year: {self.__year}")

car = car("tata","nano",2005)
print(car.getbrand()) 
car.set_year(2025)
car.display_info()
"""
class Car:
    def __init__(self, brand, model, year):
        self.__brand = brand    # private attribute
        self.__model = model    # private attribute
        self.__year = year      # private attribute

    # Getter methods to access private attributes
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    def get_year(self):
        return self.__year

    # Setter methods to modify private attributes safely
    def set_year(self, year):
        if year > 1885:  # Simple validation: the first car was invented around 1886
            self.__year = year
        else:
            print("Invalid year!")

    def display_info(self):
        print(f"Car: {self.__brand} {self.__model}, Year: {self.__year}")


# Usage:
my_car = Car("Toyota", "Corolla", 2023)

# Access private variables via getter methods
print(my_car.get_brand())  # Output: Toyota

# Modify private variable via setter method
my_car.set_year(2025)

# Show info
my_car.display_info()  # Output: Car: Toyota Corolla, Year: 2025

# Trying to directly access private variables raises AttributeError:
# print(my_car.__brand)  # This will cause an error
"""