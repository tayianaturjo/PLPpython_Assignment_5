OOP Assignment
Description


# Activity 2: Polymorphism Challenge 

class Animal:
    def move(self):
        raise NotImplementedError("Subclass must implement this method!")

class Dog(Animal):
    def move(self):
        return "Running "

class Bird(Animal):
    def move(self):
        return "Flying "

class Fish(Animal):
    def move(self):
        return "Swimming "

# Create objects
dog = Dog()
bird = Bird()
fish = Fish()

# Demonstrate polymorphism
animals = [dog, bird, fish]
for animal in animals:
    print(animal.move())
