#Create a class method and static method.
class Car:
    wheels = 4  # Class variable shared by all instances

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    @classmethod
    def number_of_wheels(cls):
        # Class method accesses class attributes via cls
        return f"All cars have {cls.wheels} wheels."

    @staticmethod
    def general_info():
        # Static method doesn't access class or instance data
        return "Cars are vehicles used for transportation."

# Usage:
print(Car.number_of_wheels())  # Output: All cars have 4 wheels.
print(Car.general_info())      # Output: Cars are vehicles used for transportation.

# You can also call these via an instance:
my_car = Car("Toyota", "Corolla")
print(my_car.number_of_wheels())  # Same output
print(my_car.general_info())       # Same output
