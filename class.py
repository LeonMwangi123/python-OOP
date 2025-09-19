# Parent Class - Animal
class Animal:
    # Constructor to initialize common attributes
    def __init__(self, name, age):
        self.name = name  # Name of the animal
        self.age = age    # Age of the animal
    
    # Method to show sound (To be overridden by child classes)
    def make_sound(self):
        print("Animal makes a sound.")

# Child Class - Cat (inherits from Animal)
class Cat(Animal):
    # Constructor to initialize Cat-specific attributes
    def __init__(self, name, age, color, breed):
        super().__init__(name, age)  # Call parent constructor for name and age
        self.color = color  # Color of the cat
        self.breed = breed  # Breed of the cat
    
    # Overriding make_sound() method
    def make_sound(self):
        print(f"{self.name} says Meow! ")
    
    # Method to display cat's information
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age} years")
        print(f"Color: {self.color}")
        print(f"Breed: {self.breed}")

# Creating Cat Objects
cat1 = Cat("Whiskers", 3, "White", "Persian")
cat2 = Cat("Shadow", 2, "Black", "Siamese")

# Display information and make sound
cat1.display_info()
cat1.make_sound()

print()  # For spacing

cat2.display_info()
cat2.make_sound()
