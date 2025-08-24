class Animal:
    def move(self):
        print("The animal moves in its own way.")

class Dog(Animal):
    def move(self):
        print("The dog runs 🐕")

class Bird(Animal):
    def move(self):
        print("The bird flies 🕊️")

class Fish(Animal):
    def move(self):
        print("The fish swims 🐟")

# Vehicles
class Vehicle:
    def move(self):
        print("The vehicle moves somehow.")

class Car(Vehicle):
    def move(self):
        print("The car drives 🚗")

class Plane(Vehicle):
    def move(self):
        print("The plane flies ✈️")

class Boat(Vehicle):
    def move(self):
        print("The boat sails 🚤")

# Polymorphism in action
things = [Dog(), Bird(), Fish(), Car(), Plane(), Boat()]

for t in things:
    t.move()
