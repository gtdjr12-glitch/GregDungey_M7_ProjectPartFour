import tkinter as tk
from tkinter import ttk, messagebox


# Add an item to the cart
def add_to_cart():
    item = item_entry.get().strip()
    quantity_text = quantity_entry.get().strip()
    category = category_var.get()

    if item == "":
        messagebox.showerror("Input Error", "Please enter an item.")
        return

    if quantity_text == "":
        messagebox.showerror("Input Error", "Please enter a quantity.")
        return

    try:
        quantity = int(quantity_text)
        if quantity <= 0:
            messagebox.showerror("Input Error", "Quantity must be greater than 0.")
            return
    except ValueError:
        messagebox.showerror("Input Error", "Quantity must be a whole number.")
        return

    display_text = f"{quantity} x {item} ({category})"
    cart_listbox.insert(tk.END, display_text)

    print(f"Added to cart: {display_text}")

    item_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    quantity_entry.insert(0, "1")

    update_total()
    status_label.config(text="Item added to cart.")


# Remove the selected item from the cart
def remove_selected():
    selected_item = cart_listbox.curselection()

    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select an item to remove.")
        return

    removed_text = cart_listbox.get(selected_item[0])
    cart_listbox.delete(selected_item[0])

    print(f"Removed from cart: {removed_text}")

    update_total()
    status_label.config(text="Selected item removed.")


# Clear all items from the cart
def clear_cart():
    cart_listbox.delete(0, tk.END)
    update_total()
    print("Cart cleared.")
    status_label.config(text="Cart cleared.")


# Start a new order
def new_order():
    clear_cart()
    item_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    quantity_entry.insert(0, "1")
    category_var.set("Produce")
    status_label.config(text="New order started.")


# Update the total items label and progress bar
def update_total():
    total_items = 0

    for entry in cart_listbox.get(0, tk.END):
        try:
            quantity = int(entry.split(" x ")[0])
            total_items += quantity
        except ValueError:
            pass

    total_label.config(text=f"Total Items: {total_items}")
    progress["value"] = min(total_items, 100)


# Show information about the program
def show_about():
    messagebox.showinfo(
        "About",
        "Nosh & Nibbles Grocery Store Application\nBuilt with Python and Tkinter."
    )


# Let Enter key add item
def add_with_enter(event):
    add_to_cart()


# Main application window
root = tk.Tk()
root.title("Nosh & Nibbles Grocery Store")
root.geometry("700x500")

# Menu bar
menubar = tk.Menu(root)
root.config(menu=menubar)

file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New Order", command=new_order)
file_menu.add_command(label="Clear Order", command=clear_cart)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="About", command=show_about)
menubar.add_cascade(label="Help", menu=help_menu)

# Main frame
content = ttk.Frame(root, padding=(10, 10, 10, 10))
content.grid(column=0, row=0, sticky=(tk.W, tk.E, tk.N, tk.S))

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=1)
content.columnconfigure(2, weight=1)

# Item label and entry
item_label = ttk.Label(content, text="Item Name:")
item_label.grid(column=0, row=0, padx=5, pady=5, sticky=tk.W)

item_entry = ttk.Entry(content, width=25)
item_entry.grid(column=1, row=0, padx=5, pady=5, sticky=(tk.W, tk.E))

# Quantity label and entry
quantity_label = ttk.Label(content, text="Quantity:")
quantity_label.grid(column=0, row=1, padx=5, pady=5, sticky=tk.W)

quantity_entry = ttk.Entry(content, width=25)
quantity_entry.grid(column=1, row=1, padx=5, pady=5, sticky=(tk.W, tk.E))
quantity_entry.insert(0, "1")

# Category radio buttons
category_var = tk.StringVar(value="Produce")

category_label = ttk.Label(content, text="Category:")
category_label.grid(column=0, row=2, padx=5, pady=5, sticky=tk.W)

produce_radio = ttk.Radiobutton(content, text="Produce", variable=category_var, value="Produce")
produce_radio.grid(column=1, row=2, padx=5, pady=5, sticky=tk.W)

dairy_radio = ttk.Radiobutton(content, text="Dairy", variable=category_var, value="Dairy")
dairy_radio.grid(column=1, row=3, padx=5, pady=5, sticky=tk.W)

bakery_radio = ttk.Radiobutton(content, text="Bakery", variable=category_var, value="Bakery")
bakery_radio.grid(column=1, row=4, padx=5, pady=5, sticky=tk.W)

frozen_radio = ttk.Radiobutton(content, text="Frozen", variable=category_var, value="Frozen")
frozen_radio.grid(column=1, row=5, padx=5, pady=5, sticky=tk.W)

# Buttons
add_button = ttk.Button(content, text="Add to Cart", command=add_to_cart)
add_button.grid(column=2, row=0, rowspan=2, padx=5, pady=5, sticky=(tk.N, tk.S, tk.E, tk.W))

remove_button = ttk.Button(content, text="Remove Selected", command=remove_selected)
remove_button.grid(column=2, row=2, padx=5, pady=5, sticky=(tk.E, tk.W))

clear_button = ttk.Button(content, text="Clear Order", command=clear_cart)
clear_button.grid(column=2, row=3, padx=5, pady=5, sticky=(tk.E, tk.W))

# Cart list
cart_label = ttk.Label(content, text="Cart:")
cart_label.grid(column=0, row=6, padx=5, pady=5, sticky=tk.W)

cart_listbox = tk.Listbox(content, height=10)
cart_listbox.grid(column=0, row=7, columnspan=3, padx=5, pady=5, sticky=(tk.W, tk.E))

# Total label
total_label = ttk.Label(content, text="Total Items: 0")
total_label.grid(column=0, row=8, columnspan=2, padx=5, pady=5, sticky=tk.W)

# Progress bar
progress = ttk.Progressbar(content, orient="horizontal", length=200, mode="determinate", maximum=100)
progress.grid(column=2, row=8, padx=5, pady=5, sticky=(tk.W, tk.E))

# Status label
status_label = ttk.Label(content, text="Waiting for input.", relief="sunken", anchor="w")
status_label.grid(column=0, row=9, columnspan=3, padx=5, pady=5, sticky=(tk.W, tk.E))

# Enter key binding
root.bind("<Return>", add_with_enter)

# Start with cursor in item entry
item_entry.focus()

# Start the event loop
root.mainloop()