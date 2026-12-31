class Parrot:

    species = "bird"

    def __init__(self, name, age):
        self.name = name
        self.age = name

blu = Parrot("Blu", 10)
woo = Parrot("Woo", 15)

blu.age = 10
woo.age = 15

print("Blu is a {}".format(blu.species))
print("Woo is a {}".format(woo.species))

print("{} is  {} years old". format( blu.name, blu.age))
print("{} is  {} years old". format( woo.name, woo.age))