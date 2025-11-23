#emonstrate inheritance (e.g., ElectricCar from Car).
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car: {self.brand} {self.model}, Year: {self.year}")

# Subclass inheriting from Car
class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_capacity):
        super().__init__(brand, model, year)  # Call the parent class constructor
        self.battery_capacity = battery_capacity  # Additional attribute for ElectricCar

    def display_battery(self):
        print(f"Battery Capacity: {self.battery_capacity} kWh")

    # Optionally override parent method
    def display_info(self):
        super().display_info()  # Call parent method
        print(f"Battery Capacity: {self.battery_capacity} kWh")

# Example usage:
tesla = ElectricCar("Tesla", "Model S", 2024, 100)
tesla.display_info()
