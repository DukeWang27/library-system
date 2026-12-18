class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.checked_out = False 

    def checkout(self):
        if self.checked_out == False:
            self.checked_out = True
            print(f"Thanks for borrowing {self.title}, happy reading")
        else:
            print(f"The book {self.title} that you selected is not available currently")


    def return_item(self):
        if self.checked_out == True:
            self.checked_out = False
            print(f"Thanks for returning {self.title} by {self.author} we hope you enjoyed it")
        else:
            print(f"The book {self.title} that you selected is already in stock")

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
