from Book import Book
from DVD import DVD

items = [Book("Dune", "Herbert"), DVD("Inception", "Nolan", 148)]
for item in items:
    print(item, "→", item.loan_days(), "days")