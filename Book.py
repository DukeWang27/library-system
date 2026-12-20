from Item import Item

class Book(Item):
    def __init__(self, title, author):
        super().__init__(title)
        self.author = author
        
    def __str__(self):
        if self.checked_out == True:
            status = "Not Available"
        else:
            status = "Available"
        return f"{self.title} by {self.author} ({status})"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        
        return (self.title == other.title and self.author == other.author)

    def __lt__(self, other): #sorting works this way
        return self.title < other.title

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}')"

        
books = [Book("Dune", "Herbert"), Book("Atomic Habits", "Clear")]
print(books)
