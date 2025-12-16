import tkinter as tk
from tkinter import messagebox
import random # Random is a python module that was used to generate random waiting times for orders

from models import (
    Order, Customer, FoodItem, DrinkItem, UserOrderObserver) # Classes imported from the models file
from ui_helpers import create_scrollable_frame # Imports a list frame from  the user interface file. This function is used to display menu items

ordering_window = None #Keeps track of the order page

def open_payment_window(order): # Creates a payment window. Only card payments can be made through the system 
    payment_window = tk.Toplevel()
    payment_window.title("Secure Payment")
    payment_window.geometry("400x450")
    payment_window.config(bg="#ffffff")
    payment_window.grab_set()  # Users can only interact with the window 

   

    tk.Label(payment_window,text=f"Total Amount: £{order.get_total():.2f}",font=("Helvetica", 16),bg="#ffffff").pack(pady=10) #Displays the total the customer is paying

    card_frame = tk.Frame(payment_window, bg="#ffffff")
    card_frame.pack(pady=20)

    def labeled_entry(label_text, show=None): # Creates the labels used to display the fields 
        row = tk.Frame(card_frame, bg="#ffffff")
        row.pack(pady=6)

        tk.Label(row, text=label_text, width=15, anchor="e", bg="#ffffff" ).pack(side="left", padx=5)

        entry = tk.Entry(row, width=25, show=show)
        entry.pack(side="left")
        return entry

    name_entry = labeled_entry("Full Name:")  
    card_entry = labeled_entry("Card Number:")
    sortcode_entry = labeled_entry("Sort Code:")
    security_entry = labeled_entry("Security Code:", show="*") # Keeps the security pin hidden for confidentiality 

  
    def confirm_payment():
        full_name = name_entry.get().strip()
        card_number = card_entry.get().strip() # Collects user input
        sort_code = sortcode_entry.get().strip()
        security_code = security_entry.get().strip()

        if not all([full_name, card_number, sort_code, security_code]):
            messagebox.showwarning("Error","Please complete all card details.",parent=payment_window) #Error handling 
            return

        if not card_number.isdigit() or len(card_number) != 16:
            messagebox.showwarning("Error","Card number must be 16 digits.",parent=payment_window) # Error handling for card umber length 
            return

        if not sort_code.isdigit() or len(sort_code) != 6:
            messagebox.showwarning("Error","Sort code must be 6 digits.",parent=payment_window) #Error handling for sort code length 
            return

        if not security_code.isdigit() or len(security_code) != 3:
            messagebox.showwarning("Error","Security code must be 3 digits.", parent=payment_window) # Error handling for security code
            return

      
        messagebox.showinfo("Payment Successful",f"£{order.get_total():.2f} paid successfully.",parent=payment_window) # Displays confirmation 

        # Changes order status to pending
        order.set_pending()  
        # Creates a random delay to simulate waiting times. Delays last between 5 to 10 seconds
        delay_ms = random.randint(5000, 10000)
        ordering_window.after(delay_ms, order.set_ready) # Changes the order status to ready after the delay

        payment_window.destroy() #Payment window is closed 

    tk.Button(payment_window,text="Pay Now",font=("Helvetica", 15),bg="#4CAF50",fg="white",width=15,command=confirm_payment).pack(pady=20) #Payment button 

def open_ordering_page(menu):
    global ordering_window # connects the variable from above. Keeps users on the page when a error message occurs
    ordering_window = tk.Toplevel() 
    ordering_window.title("Ordering Page")
    ordering_window.geometry("400x700")
    ordering_window.config(bg="#ffffff")

    current_order = Order()
    item_vars = [] #Creates an order and a list to store items from the users order

    total_var = tk.StringVar(value="Total: £0.00") # This variable stores the total cost.
    status_var = tk.StringVar(value="") # This variable stores the order status info

    tk.Label(ordering_window, text="Select Your Items", font=("Helvetica", 18, "bold"), bg="#ffffff").pack(pady=15) 
# Heading instructing users to pick items

    
    status_label = tk.Label(ordering_window, textvariable=status_var, font=("Helvetica", 14), bg="#ffffff")
    status_label.place(relx=1.0,y=10, anchor="ne") #Order status label displayed in top right corner using the place method

    user_observer = UserOrderObserver(status_var) #Creates an object that uses the observer pattern to update the order status
    current_order.add_observer(user_observer) # Attaches the observer object to the user's order

    # Customer input
    customer_frame = tk.Frame(ordering_window, bg="#ffffff")
    customer_frame.pack(pady=10)

    tk.Label(customer_frame, text="Name:", bg="#ffffff").grid(row=0, column=0, padx=5)
    name_entry = tk.Entry(customer_frame) # Creates an input field and collects the customer's name
    name_entry.grid(row=0, column=1)

    tk.Label(customer_frame, text="Phone Number:", bg="#ffffff").grid(row=1, column=0, padx=5)
    phone_entry = tk.Entry(customer_frame) # Creates an input field and collects the user's phone number
    phone_entry.grid(row=1, column=1)

    def update_total_live():
        current_order.clear_items() # Makes sure the order is new by clearing old items 
        for item, var in item_vars:
            qty = var.get()  # Checks the quanity of each item 
            for _ in range(qty):
                current_order.add_item(item) # Adds items based on the quantity 
        total_var.set(f"Total: £{current_order.get_total():.2f}") # Automatically displays the total based on the items added

    drinks_frame = create_scrollable_frame(ordering_window, "Drinks") #Contains a list of drink items
    for item in menu.get_items(): 
        if isinstance(item, DrinkItem): # Filters menu items for drinks only 
            var = tk.IntVar(value=0) #Contains the quantity of each item 
            tk.Label(drinks_frame, text=f"{item.name} — £{item.price:.2f}", bg="#ffffff").pack(anchor="w") 
            # text label displaying the name and price
            tk.Spinbox(drinks_frame, from_=0, to=20, textvariable=var, width=5, command=update_total_live).pack(anchor="w")
            # A spinbox is a widget used by customers to select items by adjusting  the quantity
            item_vars.append((item, var)) # Stores the items and their quantity to calculate the total 

    food_frame = create_scrollable_frame(ordering_window, "Food") # Contains the list of food items 
    for item in menu.get_items(): # Displays food items from the menu
        if isinstance(item, FoodItem):
            var = tk.IntVar(value=0)
            tk.Label(food_frame, text=f"{item.name} — £{item.price:.2f}", bg="#ffffff").pack(anchor="w")
            tk.Spinbox(food_frame, from_=0, to=20, textvariable=var, width=5, command=update_total_live).pack(anchor="w")
            # Spinbox collects user input
            item_vars.append((item, var)) #Stores items to calculate the total 

    tk.Label(ordering_window, textvariable=total_var, font=("Helvetica", 16, "bold"), bg="#ffffff").pack(pady=20) # Text label for the total cost

    def submit_order():
        name = name_entry.get().strip() #Collects user's name and phone number to display in the bill
        phone = phone_entry.get().strip()

        if not name or not phone:
            messagebox.showwarning("Error", "Please enter both name and phone number.", parent=ordering_window)
            return
        # Error message to ensure users include  their name and phone number before submitting the  order
        if not all(c.isalpha() or c.isspace() for c in name):
            messagebox.showwarning("Error", "Name must contain only letters and spaces.", parent=ordering_window)
            return
        # Input validation for the name field to makee sure the name is a word
        if not phone.isdigit() or len(phone) != 11:
            messagebox.showwarning("Error", "Phone number must contain exactly 11 digits.", parent=ordering_window)
            return
        # Input validation to ensure the phone number is correctly formatted
        if not current_order.items:
            messagebox.showwarning("No Selection", "Please select at least one item.", parent=ordering_window)
            return
        # Input validation to make sure the order is valid 

        current_order.customer = Customer(name, phone)
        bill_text = "You ordered:\n\n" + current_order.get_bill() #Displays the bill 
        messagebox.showinfo("Order Submitted", bill_text, parent=ordering_window)

        open_payment_window(current_order)

       

    tk.Button(ordering_window, text="Submit Order", font=("Helvetica", 16), bg="#4CAF50", fg="white", width=15, command=submit_order).pack(pady=20)
    #Submit button
    tk.Button(ordering_window, text="Back", font=("Helvetica", 14), bg="#9E9E9E", fg="white", width=15, command=ordering_window.destroy).place(x=10, y=10)
    #Back button to exit the ordering page