import tkinter as tk
from tkinter import messagebox #Imports the message box module which is used for displaying errors and confirmation messages

from models import FoodItem, DrinkItem, MenuItemFactory

menu_window = None # Checks if the menu window is open and it is used to keep users on the menu window

def open_menu_management(menu): #Function for the menu management page 
    global menu_window #Connects the menu window variable defined above to this function
    menu_window = tk.Toplevel()
    menu_window.title("Menu Management")
    menu_window.geometry("500x600")
    menu_window.config(bg="#ffffff")

    tk.Label(menu_window, text="Menu Management", font=("Helvetica", 18, "bold"), bg="#ffffff").pack(pady=10)

    list_frame = tk.Frame(menu_window, bg="#ffffff")
    list_frame.pack(pady=10) #Creates the frame which contains the list of items

    scrollbar = tk.Scrollbar(list_frame, orient="vertical")
    scrollbar.pack(side="right", fill="y") # Creates a scrollbar 

    menu_listbox = tk.Listbox(list_frame, width=40, height=12, font=("Helvetica", 12), yscrollcommand=scrollbar.set)
    menu_listbox.pack(side="left", fill="both") # Creates the list of items and connects the scrollbar 
    scrollbar.config(command=menu_listbox.yview)

    def refresh_listbox():  # Updates the list once modifications are made
        menu_listbox.delete(0, tk.END)
        for item in menu.get_items():  
            type_name = "Drink" if isinstance(item, DrinkItem) else "Food"
            menu_listbox.insert(tk.END, f"{item.name} — £{item.price:.2f} ({type_name})")

    refresh_listbox() #Calls the updated list so it can be displayed.

    add_frame = tk.Frame(menu_window, bg="#ffffff")
    add_frame.pack(pady=20) # Creates a container for the fields used to add items 

    tk.Label(add_frame, text="Name:", bg="#ffffff").grid(row=0, column=0, padx=5)
    add_name = tk.Entry(add_frame) # Collects the name of the new item
    add_name.grid(row=0, column=1)

    tk.Label(add_frame, text="Price:", bg="#ffffff").grid(row=1, column=0, padx=5)
    add_price = tk.Entry(add_frame) # Collects the price 
    add_price.grid(row=1, column=1)

    tk.Label(add_frame, text="Type:", bg="#ffffff").grid(row=2, column=0, padx=5)
    item_type_var = tk.StringVar(value="food") # Creates a drop down menu for the item type 
    tk.OptionMenu(add_frame, item_type_var, "food", "drink").grid(row=2, column=1)

    def add_item():
        name = add_name.get().strip()
        price = add_price.get().strip() # Collects user input from the fields above 
        item_type = item_type_var.get()

        if not name or not price:
            messagebox.showwarning("Error", "Enter name, price, and type.", parent=menu_window) # the parent parameter keeps users on the menu page
            return # Input validation for empty fields 

        if not all(c.isalpha() or c.isspace() for c in name):
            messagebox.showwarning("Error", "Name must contain only letters and spaces.", parent=menu_window)
            return # Ensures only words are written in the item name field

        if any(item.name.lower() == name.lower() for item in menu.get_items()):
            messagebox.showwarning("Error", "Item already exists in the menu.", parent=menu_window)
            return # Prevents duplicates from being added

        try:
            price = float(price)
            if price < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Error", "Price must be a non-negative number.", parent=menu_window)
            return # Makes sure the price given is a postive number 

        new_item = MenuItemFactory.create_item(item_type, name, price)
        menu.add_item(new_item) # Uses the factery design pattern to create a new item 

        refresh_listbox() #Updates the list of items  
        add_name.delete(0, tk.END) # Clears the fields for future use
        add_price.delete(0, tk.END)

    tk.Button(add_frame, text="Add Item", bg="#4CAF50", fg="white", width=20, command=add_item).grid(row=3, column=0, columnspan=2, pady=10) 
    # Displays the add button with a green background to attract the user's attention. Runs the add item function from the menu class

    def remove_item():
        selected = menu_listbox.curselection() #Uses the curselection method to check the position of the chosen item 
        if not selected:
            messagebox.showwarning("Error", "Select an item to remove.", parent=menu_window) #Error handling to ensure an item was chosen
            return 
        item = menu.get_items()[selected[0]]
        menu.remove_item(item) # The chosen item is gathered and deleted 
        refresh_listbox() # List of items is updated 

    tk.Button(menu_window, text="Remove Selected Item", bg="#f44336", fg="white", width=20, command=remove_item).pack(pady=10)
    # Displays the remove items button with a  red background to grab the users attention. runs the remove item function from the menu class

    def edit_item(): # Creates the edit  item function
        selected = menu_listbox.curselection() # Uses the same method to check which item has been chosen 
        if not selected:
            messagebox.showwarning("Error", "Select an item to edit.", parent=menu_window)
            return #Input validation ensures a item has been chosen 

        item = menu.get_items()[selected[0]]

        edit_window = tk.Toplevel(menu_window) # TopLevel is a class that was used to create the editing window 
        edit_window.title("Edit Item") 
        edit_window.geometry("300x150")
        edit_window.config(bg="#ffffff")

        tk.Label(edit_window, text="Name:", bg="#ffffff").grid(row=0, column=0)
        edit_name = tk.Entry(edit_window) # Creates an input field for the item name 
        edit_name.grid(row=0, column=1)
        edit_name.insert(0, item.name) #Current name is inserted so the user  can easily modify  

        tk.Label(edit_window, text="Price:", bg="#ffffff").grid(row=1, column=0)
        edit_price = tk.Entry(edit_window) # Creates an input field for the item price
        edit_price.grid(row=1, column=1) 
        edit_price.insert(0, f"{item.price:.2f}") # The current price is  inserted for modification 

        def save_edit(): # Function for saving the changes made
            new_name = edit_name.get().strip() # Collects the new item details 
            new_price = edit_price.get().strip()

            if not new_name:
                messagebox.showwarning("Error", "Name cannot be empty.",parent=edit_window)
                return #Input validation to make sure the  name field is filled
            if not all(c.isalpha() or c.isspace() for c in new_name):
                messagebox.showwarning("Error", "Name must contain only letters and spaces.",parent=edit_window)
                return # Input validation to make sure only words are used in the item name
            if any(it != item and it.name.lower() == new_name.lower() for it in menu.get_items()):
                messagebox.showwarning("Error", "Another item with this name already exists.",parent=edit_window)
                return # Input validation to prevent duplicates from being made

            try:
                new_price = float(new_price)
                if new_price < 0:
                    raise ValueError
            except ValueError:
                messagebox.showwarning("Error", "Price must be a non-negative number.")
                return # Input validation to make sure the new price is a positive number 

            menu.edit_item(item, new_name, new_price) 
            # Updates the item details for the chosen product using the  edit item method from the menu class
            refresh_listbox() # Saves changes to the list of items 
            edit_window.destroy() # Closes the edit  menu

        tk.Button(edit_window, text="Save Changes", bg="#2196F3", fg="white", command=save_edit).grid(row=2, column=0, columnspan=2, pady=10) 
         # Displays the save changes button within the edit window
    tk.Button(menu_window, text="Edit Selected Item", bg="#2196F3", fg="white", width=20, command=edit_item).pack(pady=10) 
    # Displays  the  edit item button shown on the menu management page

    tk.Button(menu_window, text="Back", font=("Helvetica", 14), bg="#9E9E9E", fg="white", width=15, command=menu_window.destroy).place(x=10, y=10)
    # Displays the  back button which returns users to the home page