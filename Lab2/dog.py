
class Dog:
    """Represent a dog with a name and age."""

    species = "mammal"

    def __init__(self, name, age):
        """Initialize the dog's name and age."""
        self.name = name
        self.age = age

    def description(self):
        """Return the dog's name and age."""
        return self.name + " is " + str(self.age) + " years old"

    def speak(self, sound):
        """Return the sound made by the dog."""
        return self.name + " says " + sound


class Bulldog(Dog):
    """Represent a Bulldog."""

    def run(self, speed):
        """Return the dog's running speed."""
        return self.name + " runs " + speed


class RussellTerrier(Dog):
    """Represent a Russell Terrier."""

    def run(self, speed):
        """Return the dog's running speed."""
        return self.name + " runs " + speed


dog1 = Bulldog("Bruno", 4)
dog2 = RussellTerrier("Rocky", 3)

print(dog1.description())
print(dog1.speak("Woof"))
print(dog1.run("slowly"))

print(dog2.description())
print(dog2.speak("Bark"))
print(dog2.run("quickly"))

print("Species:", dog1.species)
<<<<<<< HEAD
print("Dog program completed successfully on main branch.")
=======
print("Species:", dog1.species)
print("Dog program completed successfully after resolving merge conflict.")