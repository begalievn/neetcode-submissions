class Animal:
    def __init__(self, name: str):
        self.name = name
    
    def make_sound(self) -> None:
        print("Animal is making a sound")


# TODO: Create the Dog and Cat classes with make_sound method
class Dog(Animal):
    def make_sound(self) -> None:
        print(f"{self.name} says: Woof!")

class Cat(Animal):
    def make_sound(self) -> None:
        print(f"{self.name} says: Meow!")


# TODO: Create a common interface `animal_sound(animal: Animal) -> None` that takes any object of type Animal (or its subclasses) and calls its make_sound method
def animal_sound(animal: Animal) -> None:
    animal.make_sound()

# Do not change the code below
animal = Animal("Rabbit")
animal_sound(animal)

animal = Dog("Buddy")
animal_sound(animal)

animal = Cat("Whiskers")
animal_sound(animal)
