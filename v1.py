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
name_label.pack()
name_entry = tk.Entry(window)
name_entry.pack()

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

#show the total price
def calculate_total():
    food = food_var.get()
    quantity = int(quantity_entry.get())
    total_price = menu[food] * quantity
    messagebox.showinfo("Total Price", "Total Price: $" + str(total_price))

#submit button
submit_button = tk.Button(window, text="Submit", command=calculate_total)
submit_button.pack(pady=10)

def order_food():
    name = name_entry.get()
    food = food_var.get()
    quantity = int(quantity_entry.get())
    total_price = menu[food] * quantity

    messagebox.showinfo("Order Summary", "Name: " + name + "\nFood: " + food + "\nQuantity: " + str(quantity) + "\nTotal Price: $" + str(total_price, 2))


order_button = tk.Button(window, text="Order", command=order_food)
order_button.pack(pady=10)

window.mainloop()