# test_order_and_menu.py
import pytest
from models import Order, Menu, FoodItem, DrinkItem, Customer

# Mock observer to test notifications
class MockObserver:
    def __init__(self):
        self.updated_order = None

    def notify(self, order):
        self.updated_order = order

# ----------------------------
# Menu Tests
# ----------------------------
def test_menu_add_remove_edit():
    menu = Menu()
    tuna_sandwich = FoodItem("Tuna Sandwich", 5.50)
    tea = DrinkItem("Tea", 1.80)

    # Add items
    menu.add_item(tuna_sandwich)
    menu.add_item(tea)
    assert tuna_sandwich in menu.get_items()
    assert tea in menu.get_items()

    # Edit item
    menu.edit_item(tuna_sandwich, "Tuna & Cheese Sandwich", 6.00)
    assert tuna_sandwich.name == "Tuna & Cheese Sandwich"
    assert tuna_sandwich.price == 6.00

    # Remove item
    menu.remove_item(tea)
    assert tea not in menu.get_items()

# ----------------------------
# Order Tests
# ----------------------------
def test_add_clear_items_and_total():
    order = Order()
    tuna_sandwich = FoodItem("Tuna Sandwich", 5.50)
    tea = DrinkItem("Tea", 1.80)

    # Add items
    order.add_item(tuna_sandwich)
    order.add_item(tea)
    order.add_item(tea)  # 2 teas
    assert len(order.items) == 3

    # Total calculation
    assert order.get_total() == 5.50 + 1.80 + 1.80

    # Clear items
    order.clear_items()
    assert order.items == []
    assert order.get_total() == 0.0

def test_get_bill_with_customer():
    order = Order()
    tuna_sandwich = FoodItem("Tuna Sandwich", 5.50)
    tea = DrinkItem("Tea", 1.80)
    order.add_item(tuna_sandwich)
    order.add_item(tea)

    # Assign customer
    customer = Customer("Alice", "07123456789")
    order.customer = customer

    bill = order.get_bill(tax_rate=0.1)
    assert "Alice" in bill
    assert "07123456789" in bill
    assert "Tuna Sandwich - £5.50" in bill
    assert "Tea - £1.80" in bill
    assert "Subtotal: £7.30" in bill
    assert "Tax (10%): £0.73" in bill
    assert "Total: £8.03" in bill

def test_order_status_and_observer():
    order = Order()
    observer = MockObserver()
    order.add_observer(observer)

    # Set pending
    order.set_pending()
    assert order.status == "Pending"
    assert observer.updated_order.status == "Pending"
    assert 5 <= order.estimated_time <= 15  # Estimated time generated randomly

    # Set ready
    order.set_ready()
    assert order.status == "Ready"
    assert observer.updated_order.status == "Ready"
