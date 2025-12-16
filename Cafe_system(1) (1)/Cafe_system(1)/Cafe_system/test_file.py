# test ordering page file
import pytest #Imports the pytest module for unit testing 
from models import Order, Menu, FoodItem, DrinkItem, Customer,MenuItemFactory

# Mock observer to test notifications
class MockObserver:
    def __init__(self):
        self.updated_order = None

    def notify(self, order):
        self.updated_order = order

def test_create_food_item():
    item = MenuItemFactory.create_item("food", "Tuna Sandwich", 3.00)
    assert isinstance(item, FoodItem)
    assert item.name == "Tuna Sandwich" # Checks if the create food item method works 
    assert item.price == 3.00

def test_create_drink_item():
    item = MenuItemFactory.create_item("drink", "Tea", 2.00)
    assert isinstance(item, DrinkItem)
    assert item.name == "Tea" # Checks if the create a drink item method works 
    assert item.price == 2.00 # Verifies the price 

def test_create_item_invalid_type():
    with pytest.raises(ValueError) as exc_info:
        MenuItemFactory.create_item("dessert", "Cake", 3.50) # Checks if the error handling works 
    assert "Unknown item type" in str(exc_info.value)

# Tests for the Menu class 
def test_menu_add_remove_edit():
    menu = Menu()
    tuna_sandwich = FoodItem("Tuna Sandwich", 3.00) # creates items for testing 
    tea = DrinkItem("Tea", 2.00)

    # Edit item
    menu.edit_item(tuna_sandwich, "Tuna & Cheese Sandwich", 3.50)
    assert tuna_sandwich.name == "Tuna & Cheese Sandwich" # Checks if the name and price has been changed
    assert tuna_sandwich.price == 3.50

    # Remove item
    menu.remove_item(tea) # tea item is removed from the menu 
    assert tea not in menu.get_items() # Checks if the remove method works by making sure tea is not in the menu


# Tests for the order class
def test_add_clear_items_and_total():
    order = Order()
    tuna_sandwich = FoodItem("Tuna Sandwich", 3.50)
    tea = DrinkItem("Tea", 2.00)

    # Adds items to order 
    order.add_item(tuna_sandwich) 
    order.add_item(tea)
    order.add_item(tea)  
    assert len(order.items) == 3 # Checks the number of items in the order. 

 
    assert order.get_total() == 3.50 + 2.00 + 2.00 # Verifies if the total calculation works 

    # Checks if the clear method removes all order items 
    order.clear_items()
    assert order.items == [] # Checks if the order list is empty
    assert order.get_total() == 0.0 # Checks if the total is 0

def test_get_bill_with_customer():
    order = Order()
    tuna_sandwich = FoodItem("Tuna Sandwich", 3.50)
    tea = DrinkItem("Tea", 2.00) # Adds items to the order
    order.add_item(tuna_sandwich)
    order.add_item(tea)

    # Assign customer
    customer = Customer("Alice", "07123456789") # Creates a customer and their details
    order.customer = customer # Adds the customer to the order 

    bill = order.get_bill(tax_rate=0.1) #tests if the bill generation works 
    assert "Alice" in bill
    assert "07123456789" in bill
    assert "Tuna Sandwich - £3.50" in bill
    assert "Tea - £2.00" in bill
    assert "Subtotal: £5.50" in bill
    assert "Tax (10%): £0.55" in bill
    assert "Total: £6.05" in bill

def test_order_status_and_observer(): #Tests the order status feature and observer class 
    order = Order() #Creates an object for the order 
    observer = MockObserver() # Creates an observer to alert the system for changes 
    order.add_observer(observer)

    # Checks if the pending order status works
    order.set_pending()
    assert order.status == "Pending"
    assert observer.updated_order.status == "Pending"
    assert 5 <= order.estimated_time <= 15  

    # Checks if the ready order status works
    order.set_ready()
    assert order.status == "Ready"
    assert observer.updated_order.status == "Ready"
