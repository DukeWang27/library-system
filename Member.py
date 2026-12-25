class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []

    def borrow(self, item):
        item.checkout()
        self.borrowed.append(item)

    def __str__(self):
        return f"{self.name} ({len(self.borrowed)} items borrowed)"

    def give_back(self, item):
        item.return_item()
        self.borrowed.remove(item)