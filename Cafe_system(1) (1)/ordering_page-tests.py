import pytest
from unittest.mock import MagicMock, patch

# Import the function under test
import ordering_page


@pytest.fixture
def mock_menu():
    """Creates a fake menu with one food and one drink."""
    food = MagicMock()
    food.name = "Burger"
    food.price = 5.00

    drink = MagicMock()
    drink.name = "Cola"
    drink.price = 2.00

    from models import FoodItem, DrinkItem
    food.__class__ = FoodItem
    drink.__class__ = DrinkItem

    menu = MagicMock()
    menu.get_items.return_value = [food, drink]
    return menu


@pytest.fixture
def mock_order():
    with patch("ordering_page.Order") as MockOrder:
        order = MockOrder.return_value
        order.items = []
        order.get_total.return_value = 7.00
        order.get_bill.return_value = "Burger x1\nCola x1\nTotal: £7.00"
        yield order


@patch("ordering_page.messagebox.showwarning")
@patch("ordering_page.tk.Toplevel")
def test_submit_order_missing_name(mock_toplevel, mock_warning, mock_menu):
    """
    Should warn if name is missing
    """
    ordering_page.open_ordering_page(mock_menu)

    # Trigger submit without name
    submit_button = mock_toplevel.return_value.children["!button"]
    submit_button.invoke()

    mock_warning.assert_called_once()
    assert "Please enter both name and phone number" in mock_warning.call_args[0][1]


@patch("ordering_page.messagebox.showwarning")
@patch("ordering_page.tk.Toplevel")
def test_invalid_phone_number(mock_toplevel, mock_warning, mock_menu):
    """
    Phone number must be exactly 11 digits
    """
    ordering_page.open_ordering_page(mock_menu)

    # Simulate entries
    window = mock_toplevel.return_value
    entries = [w for w in window.children.values() if hasattr(w, "get")]

    name_entry, phone_entry = entries[:2]
    name_entry.get.return_value = "John"
    phone_entry.get.return_value = "123"

    submit_button = window.children["!button"]
    submit_button.invoke()

    mock_warning.assert_called_once()
    assert "exactly 11 digits" in mock_warning.call_args[0][1]


@patch("ordering_page.messagebox.showwarning")
@patch("ordering_page.tk.Toplevel")
def test_no_items_selected(mock_toplevel, mock_warning, mock_menu):
    """
    Should warn if no menu items are selected
    """
    ordering_page.open_ordering_page(mock_menu)

    window = mock_toplevel.return_value
    entries = [w for w in window.children.values() if hasattr(w, "get")]

    name_entry, phone_entry = entries[:2]
    name_entry.get.return_value = "Alice"
    phone_entry.get.return_value = "07123456789"

    submit_button = window.children["!button"]
    submit_button.invoke()

    mock_warning.assert_called_once()
    assert "select at least one item" in mock_warning.call_args[0][1]


@patch("ordering_page.random.randint", return_value=100)
@patch("ordering_page.messagebox.showinfo")
@patch("ordering_page.tk.Toplevel")
def test_successful_order_submission(mock_toplevel, mock_info, mock_rand, mock_menu):
    """
    Valid order should submit, show bill, and change status
    """
    ordering_page.open_ordering_page(mock_menu)

    window = mock_toplevel.return_value
    entries = [w for w in window.children.values() if hasattr(w, "get")]

    name_entry, phone_entry = entries[:2]
    name_entry.get.return_value = "Bob"
    phone_entry.get.return_value = "07123456789"

    # Simulate item selected
    from models import Order
    Order.return_value.items = ["Burger"]

    submit_button = window.children["!button"]
    submit_button.invoke()

    mock_info.assert_called_once()
    assert "You ordered" in mock_info.call_args[0][1]
