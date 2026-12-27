
class Dog:
    species = "mammal"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def description(self):
        return self.name + " is " + str(self.age) + " years old"

    def speak(self, sound):
        return self.name + " says " + sound


class Bulldog(Dog):
    def run(self, speed):
        return self.name + " runs " + speed


class RussellTerrier(Dog):
    def run(self, speed):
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
print("Dog class and inheritance demonstration completed.")