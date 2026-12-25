from Item import Item
class DVD(Item):
    def __init__(self, title, director, minutes):
        super().__init__(title)
        self.director = director
        self.minutes = minutes

    def __str__(self):
        return f"{self.title} directed by {self.director}, {self.minutes} min ({self.status()})"

    def loan_days(self):
        return 7

    def __repr__(self):
        return f"DVD('{self.title}', '{self.director}', {self.minutes})"