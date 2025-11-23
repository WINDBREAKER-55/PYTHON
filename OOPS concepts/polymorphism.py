#Demonstrate polymorphism using a shared method.
class Car:
    def start(self):
        print("Car engine starting...")

class ElectricCar(Car):
    def start(self):
        print("Electric car powering on silently...")

class Motorcycle:
    def start(self):
        print("Motorcycle engine roaring to life...")

def start_vehicle(vehicle):
    vehicle.start()  # Calls the start method appropriate to the object

# Create instances
car = Car()
tesla = ElectricCar()
bike = Motorcycle()

# Demonstrate polymorphism
for vehicle in (car, tesla, bike):
    start_vehicle(vehicle)
