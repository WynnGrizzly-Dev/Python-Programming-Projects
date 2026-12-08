# Week 2: Use input and arithmetic to make a small shop receipt.
notebook_price = 3.00
pen_price = 0.85
folder_price = 1.20
discount_rate = 0.10

print("Campus Shop")
print(f"Notebook: GBP {notebook_price:.2f}")
print(f"Pen:      GBP {pen_price:.2f}")
print(f"Folder:   GBP {folder_price:.2f}")

name = input("\nYour name: ")
notebooks = int(input("How many notebooks? "))
pens = int(input("How many pens? "))
folders = int(input("How many folders? "))

notebook_cost = notebooks * notebook_price
pen_cost = pens * pen_price
folder_cost = folders * folder_price
items = notebooks + pens + folders
subtotal = notebook_cost + pen_cost + folder_cost
discount = round(subtotal * discount_rate, 2)
total = subtotal - discount

print("\nReceipt for", name)
print("-" * 30)
print(f"{notebooks} notebooks: GBP {notebook_cost:.2f}")
print(f"{pens} pens:      GBP {pen_cost:.2f}")
print(f"{folders} folders:   GBP {folder_cost:.2f}")
print(f"Total items:  {items}")
print(f"Subtotal:     GBP {subtotal:.2f}")
print(f"{discount_rate:.0%} discount: GBP {discount:.2f}")
print(f"Amount due:   GBP {total:.2f}")