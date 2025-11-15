class Dog:
    species = "Canine"
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    def show_details(self):
        print("Dog Name:", self.name)
        print("Dog Breed:", self.breed)
        print("Species:", Dog.species)
        print("-" * 20)
dog1 = Dog("Bruno", "German Shepherd")
dog2 = Dog("Charlie", "Labrador")
dog1.show_details()
dog2.show_details()
