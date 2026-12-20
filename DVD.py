from Item import Item
class DVD(Item):
    def __init__(self, title, director, minutes):
        super().__init__(title)
        self.director = director
        self.minutes = minutes

    def __str__(self):
        return f"{self.title} directed by {self.director}, {self.minutes} min ({self.status})"


if __name__ == "__main__":
    d = DVD("Inception", "Nolan", 148)
    print(d)
    d.checkout()
    d.checkout()      # should say not available
    print(d)