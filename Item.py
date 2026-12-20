from abc import ABC, abstractmethod

class Item(ABC):
    def __init__(self, title):
        self.title = title
        self.checked_out = False

    def checkout(self):
            if self.checked_out == False:
                self.checked_out = True
                print(f"Thanks for borrowing {self.title}, happy reading")
            else:
                print(f"The item {self.title} that you selected is not available currently")
    
    def return_item(self):
        if self.checked_out == True:
            self.checked_out = False
            print(f"Thanks for returning {self.title} we hope you enjoyed it")
        else:
            print(f"The item {self.title} that you selected is already in stock")

    def status(self):
        if self.checked_out == True:
             return "Not Available"
        else:
            return "Available"

    @abstractmethod
    def loan_days(self):
        pass

if __name__ == "__main__":
    i = Item("Mystery thing")