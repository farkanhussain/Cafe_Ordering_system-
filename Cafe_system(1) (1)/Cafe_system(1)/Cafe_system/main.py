import tkinter as tk #Imports Tkinter for the GUI interface

from models import Menu, MenuItemFactory #Imports the menu and MenuItemFactory class from the models file
from ordering_page import open_ordering_page #Imports the ordering page file so it can be opened through the place order button
from menu_management_page import open_menu_management #Imports the menu management page so it can be opened through the manage menu button 

menu = Menu() #Creates a menu object from the menu class in the models file
#Items are added to the menu object 
menu.add_item(MenuItemFactory.create_item("drink", "Tea", 2.50))
menu.add_item(MenuItemFactory.create_item("drink", "Coffee", 3.00))
menu.add_item(MenuItemFactory.create_item("drink", "Latte", 3.50))
menu.add_item(MenuItemFactory.create_item("drink", "Hot Chocolate", 3.20))
menu.add_item(MenuItemFactory.create_item("drink", "Espresso", 3.00))
# The factory pattern is used to create items 
menu.add_item(MenuItemFactory.create_item("food", "Tuna Sandwich", 4.50))
menu.add_item(MenuItemFactory.create_item("food", "Chicken Sandwich", 3.50))
menu.add_item(MenuItemFactory.create_item("food", "Egg Sandwich", 4.50))
menu.add_item(MenuItemFactory.create_item("food", "Chicken Wrap", 5.00))
menu.add_item(MenuItemFactory.create_item("food", "Croissant", 2.80))
menu.add_item(MenuItemFactory.create_item("food", "Muffin", 2.60))
menu.add_item(MenuItemFactory.create_item("food", "Bagel", 2.20))
menu.add_item(MenuItemFactory.create_item("food", "Cake slice", 2.50))

root = tk.Tk()
root.title("Cafe Ordering System") #Creates the home page
root.geometry("500x500") #Sets the size of the window

tk.Label(root, text="Cafe Ordering System",font=("Helvetica", 18, "bold")).pack(pady=10) #Title for the home page 

tk.Button(root, text="Place Order", width=30,command=lambda: open_ordering_page(menu)).pack(pady=25)
# Creates buttons for the order page and the menu management page. The lamba function is used to run the functions in each file 
tk.Button(root, text="Manage Menu", width=30,command=lambda: open_menu_management(menu)).pack(pady=25)

root.mainloop() #Displays the ordering system and keeps it open so users can interact 
