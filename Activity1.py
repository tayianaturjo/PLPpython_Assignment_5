# Assignment 1: Design Your Own Class 

class Smartphone:
    # Constructor with attributes
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = battery  # encapsulated (private attribute)

    # Method to display phone info
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage."

    # Method to simulate charging
    def charge(self, amount):
        self.__battery += amount
        if self.__battery > 100:
            self.__battery = 100
        return f"Battery charged to {self.__battery}%"

    # Getter for battery (encapsulation)
    def get_battery(self):
        return f"Battery: {self.__battery}%"


# Subclass: Inheritance example
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery, refresh_rate):
        # Inherit attributes from parent
        super().__init__(brand, model, storage, battery)
        self.refresh_rate = refresh_rate

    # Polymorphism (override phone_info)
    def phone_info(self):
        return f"{self.brand} {self.model} (Gaming) with {self.storage}GB and {self.refresh_rate}Hz display."


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 80)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 512, 60, 165)

# Demonstration
print(phone1.phone_info())
print(phone1.charge(15))
print(phone1.get_battery())

print(phone2.phone_info())
print(phone2.charge(30))
print(phone2.get_battery())
