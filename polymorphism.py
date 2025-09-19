# Parent Class - Vehicle
class Vehicle:
    # Method to be overridden
    def move(self):
        print("Vehicle is moving")

# Child Class - Car inherits from Vehicle
class Car(Vehicle):
    # Overriding move() method
    def move(self):
        print("Driving ")

# Child Class - Plane inherits from Vehicle
class Plane(Vehicle):
    # Overriding move() method
    def move(self):
        print("Flying ")

# Child Class - Bicycle inherits from Vehicle
class Bicycle(Vehicle):
    # Overriding move() method
    def move(self):
        print("Pedaling ")

# Creating list of vehicles (polymorphism in action)
vehicles = [Car(), Plane(), Bicycle()]

# Loop through all vehicles and call move() method
for v in vehicles:
    v.move()
    # Each vehicle will call its own move() method