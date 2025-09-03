class Superhero:
    def __init__(self, name, power, health, speed):
        self.name = name
        self.power = power
        self.health = health
        self.speed = speed

    def use_power(self):
        print(f"{self.name} is using their {self.power} power!")

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} took {damage} damage. Current health: {self.health}")

    def run(self):
        print(f"{self.name} is running at {self.speed} km/h!")

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Power: {self.power}")
        print(f"Health: {self.health}")
        print(f"Speed: {self.speed}")

class FlyingSuperhero(Superhero):
    def __init__(self, name, power, health, speed, flight_speed):
        super().__init__(name, power, health, speed)
        self.flight_speed = flight_speed

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h!")

    def display_info(self):
        super().display_info()
        print(f"Flight Speed: {self.flight_speed}")

class SuperheroWithSuperStrength(Superhero):
    def __init__(self, name, power, health, speed, strength_level):
        super().__init__(name, power, health, speed)
        self.strength_level = strength_level

    def lift(self):
        print(f"{self.name} is lifting with their strength level of {self.strength_level}!")

    def display_info(self):
        super().display_info()
        print(f"Strength Level: {self.strength_level}")





class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🛥")

class Animal:
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        print("Running 🐶")

class Bird(Animal):
    def move(self):
        print("Flying 🐦")

class Fish(Animal):
    def move(self):
        print("Swimming 🐟")

vehicles = [Car(), Plane(), Boat()]
animals = [Dog(), Bird(), Fish()]

print("Vehicles:")
for vehicle in vehicles:
    vehicle.move()

print("\nAnimals:")
for animal in animals:
    animal.move()
