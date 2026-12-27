
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def description(self):
        return self.name + " is " + str(self.age) + " years old"


class Bulldog(Dog):
    pass


class RussellTerrier(Dog):
    pass


dog1 = Bulldog("Bruno", 4)
dog2 = RussellTerrier("Rocky", 3)
dog3 = Dog("Tommy", 5)

print("dog1 is Dog:", isinstance(dog1, Dog))
print("dog1 is Bulldog:", isinstance(dog1, Bulldog))
print("dog1 is RussellTerrier:", isinstance(dog1, RussellTerrier))

print("dog2 is Dog:", isinstance(dog2, Dog))
print("dog2 is RussellTerrier:", isinstance(dog2, RussellTerrier))
print("dog2 is Bulldog:", isinstance(dog2, Bulldog))

print("dog3 is Dog:", isinstance(dog3, Dog))
print("dog3 is Bulldog:", isinstance(dog3, Bulldog))
