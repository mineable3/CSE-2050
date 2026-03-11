class Foo:

    def __init__(self, name: str, profession: str) -> None:
        """
        Args:
            name: str = The name of Foo
            profession: str = The current field Foo is working in
        """
        self.name = name
        self.profession = profession

    def __repr__(self) -> str:
        """
        Returns a human readable representation of Foo
        """
        return f"Foo({self.name}, {self.profession})"
    
    def speak(self) -> str:
        """
        Returns a hello message from Foo
        """
        return f"{self.name} says hello!"

