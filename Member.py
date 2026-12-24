class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []

    def borrow(self, item):
        item.checkout()
        self.borrowed(item)
        