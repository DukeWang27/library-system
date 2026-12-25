from Book import Book
from DVD import DVD
from Library import Library
from exceptions import ItemNotFound

lib = Library()
lib.add(Book("Dune", "Herbert"))
lib.add(DVD("Inception", "Nolan", 148))

print(len(lib))
print(lib[0])
print("Dune" in lib)
print("Matrix" in lib)

for item in lib:
    print(item)

print(lib.find("Inception"))

try:
    lib.find("Matrix")
except ItemNotFound as e:
    print("Error:", e)