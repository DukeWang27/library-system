from abc import ABC, abstractmethod
from exceptions import AlreadyCheckedOut, NotCheckedOut
class Item(ABC):
    def __init__(self, title):
        self.title = title
        self.checked_out = False

    def checkout(self):
            if self.checked_out == False:
                self.checked_out = True
                print(f"Thanks for borrowing {self.title}, happy reading")
            else:
                raise AlreadyCheckedOut(f"{self.title} is already checked out")
            
    def return_item(self):
        if self.checked_out == True:
            self.checked_out = False
            print(f"Thanks for returning {self.title} we hope you enjoyed it")
        else:
            raise NotCheckedOut(f"{self.title} is not checked out")
    def status(self):
        if self.checked_out == True:
             return "Not Available"
        else:
            return "Available"

    @abstractmethod
    def loan_days(self):
        pass

