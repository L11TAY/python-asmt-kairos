from os import name
import tkinter as tk
from tkinter import messagebox

menu= {
    "buger": 5.99,
    "pizza": 8.99,
    "fries": 2.99,
    "coca": 1.99,
}

#make window
window = tk.Tk()
window.title("Food Order")
window.geometry("400x400")

#title
label= tk.Label(window, text="Food Order", font=("Arial", 20))
label.pack(pady=10)

#customer name
name_label = tk.Label(window, text="Customer Name:")
name_label.pack(pady=5)
name_entry = tk.Entry(window)
name_entry.pack(pady=5)

#choose food
food_label = tk.Label(window, text="Choose Food:")
food_label.pack()
food_var = tk.StringVar(value="buger")
for food in menu.keys():
    tk.Radiobutton(window, text=food, variable=food_var, value=food).pack()

#quantity
quantity_label = tk.Label(window, text="Quantity:")
quantity_label.pack()
quantity_entry = tk.Entry(window)
quantity_entry.pack()

#delivery option
delivery_var = tk.BooleanVar()
tk.Checkbutton(window, text="Delivery (+$5.00)", variable=delivery_var).pack(pady=10)

#show the total price
def calculate_total():
    name = name_entry.get()
    food = food_var.get()
    quantity = int(quantity_entry.get())
    total_price = menu[food] * quantity
    delivery = "No"
    if delivery_var.get():
        total_price += 5.00
        delivery = "Yes"
    receipt = "------ RECEIPT ------\nCustomer Name: " + name + "\nFood: " + food + "\nQuantity: " + str(quantity) + "\nDelivery: " + delivery + "\n---------------------\nTotal Price: $" + str(total_price) + "\n---------------------"
    messagebox.showinfo("Receipt", receipt)

#submit button
submit_button = tk.Button(window, text="Submit", command=calculate_total)
submit_button.pack(pady=10)

def order_food():
    name = name_entry.get()
    food = food_var.get()
    #validate name
    if name == "":
        messagebox.showerror("Error", "Please enter your name.")
        name_entry.focus_set()
        return

#validate quantity
    if quantity_entry.get() == "":
        messagebox.showerror("Error", "Please enter the quantity.")
        quantity_entry.focus_set()
        return

    quantity = int(quantity_entry.get())
    total_price = menu[food] * quantity
    if delivery_var.get():
        total_price += 5.00

    messagebox.showinfo("Order Summary", "Name: " + name + "\nFood: " + food + "\nQuantity: " + str(quantity) + "\nTotal Price: $" + str(total_price))

order_button = tk.Button(window, text="Order", command=order_food)
order_button.pack(pady=10)

window.mainloop()