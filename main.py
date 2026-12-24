from Book import Book
from DVD import DVD
from exceptions import LibraryError

d = DVD("Inception", "Nolan", 148)
d.checkout()

try:
    d.checkout()
except LibraryError as e:
    print("Error:", e)



print("Program keeps running!")