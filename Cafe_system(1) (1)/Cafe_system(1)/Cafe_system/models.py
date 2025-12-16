import random
import tkinter as tk

class MenuItem:
    # Base class for the food and drink items 
    def __init__(self, name, price):
        self.name = name
        self.price = price

class FoodItem(MenuItem): 
    pass 
 # Subclasses which inherit their attributes from the MenuItem class
class DrinkItem(MenuItem):
    pass

# Factory design pattern used to create and categorize menu items
class MenuItemFactory:
    """Factory to create menu items."""
    @staticmethod # Static method means a object does not need to be created to access the create item method
    def create_item(item_type, name, price): # Method used to create items based on the type given 
        item_type = item_type.lower() # Changes the item type to lower case to prevent case sensitive issues 
        if item_type == "food": # Creates a food item 
            return FoodItem(name, price)
        elif item_type == "drink": # Creates a drink item 
            return DrinkItem(name, price)
        else:
            raise ValueError(f"Unknown item type: {item_type}") # Error handling for incorrect types of items


# Customer class which stores the user's name and phone number. 
class Customer:
    def __init__(self, name, phone_number):
        self.name = name 
        self.phone_number = phone_number


# Menu class with methods for adding, removing,editing and gathering items 
class Menu:
    def __init__(self):
        self.items = [] # Creates a new list to store items in

    def add_item(self, item: MenuItem):
        self.items.append(item) #adds items to the list 

    def remove_item(self, item: MenuItem):
        if item in self.items: #Checks if the item is in the list and removes it 
            self.items.remove(item)

    def edit_item(self, item: MenuItem, new_name, new_price):
        item.name = new_name #Changes the name and price of menu items 
        item.price = float(new_price)

    def get_items(self): # Calls all of the items in the list 
        return self.items


# Base class inherited by the UserOrderObserver class for order tracking 
class OrderObserver:
    def notify(self, order):
        raise NotImplementedError
     # This method is used in the order tracking class. The NotIplementedError was used as a reminder that it needs to be overwritten

class OrderSubject: # This class manages observer objects for orders 
    def __init__(self):
        self._observers = [] # Creates a empty list where observers can be stored 
    

    def add_observer(self, obs: OrderObserver): # This method adds observers to the list so they can be assigned to a order 
        self._observers.append(obs)

    def remove_observer(self, obs: OrderObserver): 
        self._observers.remove(obs)
        # This method removes observers from the list when they are no longer needed 

    def notify_observers(self, order): # This method is used to alert observers assigned to the current order 
        for obs in self._observers:
            obs.notify(order)


# The order class is respoonsible for handling customer orders and generating the bill
class Order(OrderSubject): # Inherits all of OrderSubject's methods and attributes
    def __init__(self):
        super().__init__() # Creates the attributes needed for managing orders 
        self.items = []  # Stores the items ordered by the customer 
        self.status = "Pending" # Sets the order status to pending as default
        self.estimated_time = 0  # The estimate time for preparing the order is given in minutes
        self.customer = None #Stores the customer's details 

    def add_item(self, item: MenuItem): # Adds menu items to the order 
        self.items.append(item)

    def clear_items(self): # Removes all the items in the order 
        self.items = []

    def get_total(self, tax_rate=0.0): # This is the method used to calculate the total with the tax amount included
        subtotal = sum(item.price for item in self.items)
        return subtotal * (1 + tax_rate) 


    def get_bill(self, tax_rate=0.1): # This function displays the bill
        subtotal = sum(item.price for item in self.items)
        tax_amount = subtotal * tax_rate # Calculates the amount 
        total = subtotal + tax_amount
        bill_text = "====== Bill ======\n" # Format for the bill
        if self.customer:
            bill_text += f"Customer: {self.customer.name}\nPhone: {self.customer.phone_number}\n\n" # Retrieves and displays customers detials 
        for item in self.items:
            bill_text += f"{item.name} - £{item.price:.2f}\n" # This code displays the name and price of each item ordered
        bill_text += f"\nSubtotal: £{subtotal:.2f}"
        bill_text += f"\nTax ({tax_rate*100:.0f}%): £{tax_amount:.2f}" # This code illustrates how the total was calculated 
        bill_text += f"\nTotal: £{total:.2f}"
        bill_text += "\n=============" 
        return bill_text # Sends the bill generated to the ordering page 

    def set_pending(self): # This function changes the order status to pending to let the user know it is being prepared
        self.status = "Pending" # Text displayed
        self.estimated_time = random.randint(5, 15) # Generates a random time for demonstration purposes 
        self.notify_observers(self) # This method alerts observers of changes to the order and it ws inherited by the OrderSubject class

    def set_ready(self): # This function changes the order status to ready 
        self.status = "Ready" # Text displayed 
        self.notify_observers(self) 

class UserOrderObserver(OrderObserver): # Inherits attributes and methods from the OrderObserver class 
    def __init__(self, label_var: tk.StringVar):
        self.label_var = label_var 
# Creates a GUI label so the  Tkinter StringVar variable can be stored. This variable was chosen becuase it automatically updates the label

    def notify(self, order): # This is the  method used to notify users when their order is ready 
        if order.status == "Pending":
            self.label_var.set(f"Order status: Pending (Est. {order.estimated_time} min)") # message displayed  for pending orders 
        else:
            self.label_var.set(f"Order status: {order.status}") # Message displayed for orders that are ready 