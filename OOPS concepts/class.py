#Create a class Car with attributes brand, model, year. Q 1-4 is completed here

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand    # Car brand (e.g., "Toyota")
        self.model = model    # Car model (e.g., "Corolla")
        self.year = year      # Manufacturing year (e.g., 2023)

    def display_info(self):
        print(f"Car: {self.brand} {self.model}, Year: {self.year}")

# Example usage:
my_car = Car("Toyota", "Corolla", 2023)
my_car2 = Car("lamborghini","GT",1990)
my_car.display_info() 
my_car2.display_info()