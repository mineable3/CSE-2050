class Animal:
    def __init__(self, name: str, species="animal", sound="hi") -> None:
        """
        Args:
            name (str): The name of this animal
            species (str): The species of animal, defaults to "animal"
            sound (str): The sound this animal makes, defaults to "hi"
        """
        self.name = name
        self.species = species
        self.sound = sound
    
    def speak(self) -> str:
        """
        Creates a greeting for this animal
        """
        return f"{self.name}, a {self.species}, says {self.sound}!"

    def __repr__(self) -> str:
        """
        Returns a string with all the relevant information about this class
        """
        return f"Animal({self.name}, {self.species}, {self.sound})"

class Dog(Animal):
    def __init__(self, name: str, is_good_boy=True) -> None:
        """
        Args:
            name (str): The name of this dog
            is_good_boy (bool): Is this dog a good boy? Defaults to True
        """
        super().__init__(name, "dog", "ruff")
        self.is_good_boy = is_good_boy

    def __repr__(self) -> str:
        """
        Returns a string with all the relevant information about this class
        """
        return f"Dog({self.name})"

class Cat(Animal):
    def __init__(self, name: str, species="cat", sound="meow") -> None:
        """
        Args:
            name (str): The name of the cat
            species (str): The species of cat, defaults to "cat"
            sound (str): The sound this cat makes, defaults to "meow"
        """
        super().__init__(name, species, sound)

    def __repr__(self) -> str:
        """
        Returns a string with all the relevant information about this class
        """
        return f"Cat({self.name}, {self.species}, {self.sound})"

