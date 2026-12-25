from exceptions import ItemNotFound

class Library:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __contains__(self, title):
        try:
            self.find(title)
            return True
        except ItemNotFound:
            return False

    def __iter__(self):
        return iter(self.items)

    def find(self, title):
        for item in self.items:
            if item.title == title:
                return item

        raise ItemNotFound(f"{title} is not in the library right now!")