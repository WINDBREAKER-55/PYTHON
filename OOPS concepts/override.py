#override a method in child class
class car :
    def display(self):
        print("this is generic car")
class elecar(car):
    def display(self):
        print("This is electric car")
car = car()
electric_car = elecar()
car.display()
electric_car.display()
"""
class Car:
    def display_info(self):
        print("This is a generic car.")

class ElectricCar(Car):
    def display_info(self):
        # Overriding the parent method
        print("This is an electric car.")

# Create objects
car = Car()
electric_car = ElectricCar()

car.display_info()        # Output: This is a generic car.
electric_car.display_info()  # Output: This is an electric car.
"""