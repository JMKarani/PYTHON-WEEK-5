# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self):
        print(f"{self.brand} {self.model} is charging. Battery at {self.battery}%.")

# Subclass (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # call parent constructor
        self.cooling_system = cooling_system
    
    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.cooling_system}!")

# Example usage
phone1 = Smartphone("Samsung", "S23", "256GB", 80)
phone2 = GamingPhone("Asus", "ROG Phone 7", "512GB", 90, "Liquid Cooling")

phone1.call("0712345678")
phone1.charge()

phone2.call("0798765432")
phone2.play_game("PUBG")
