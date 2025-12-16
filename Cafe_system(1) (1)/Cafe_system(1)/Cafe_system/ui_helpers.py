import tkinter as tk

def create_scrollable_frame(parent, title):# Creates  a frame with a integrated scrollbar. This is used in the food and drink item frames 
    container = tk.LabelFrame(parent, text=title, font=("Helvetica", 14, "bold"), bg="#ffffff", padx=10, pady=10)
     # sets the background color and font 
    container.pack(fill="x", padx=20, pady=5) # creates margins within the list to improve readiblity

    canvas = tk.Canvas(container, bg="#ffffff", height=150) #Creates a canvas which will contain menu items 
    scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview) # Creates the scrollbar 
    scrollable_frame = tk.Frame(canvas, bg="#ffffff") # Creates a frame within the canvas to display the items

    scrollable_frame.bind( "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")) )
    # The size of the canvas adjusts based on the amount of items

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw") # This piece of code adds the scrollbar to the canvas 
    canvas.configure(yscrollcommand=scrollbar.set) #Syncs the scrollbar with the canvas 

    canvas.pack(side="left", fill="both", expand=True) # Positions the content on the left and allows it to fill all the free space 
    scrollbar.pack(side="right", fill="y") # Positions the scrollbar on the right 

    return scrollable_frame # Allows the frame to be used in other functions 
