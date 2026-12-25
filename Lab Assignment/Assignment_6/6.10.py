# Given a dictionary of product names and prices, increase the price of every product by 10% and display the updated dictionary.

products = {
    "Notebook": 3.50,
    "Pen": 1.25,
    "Backpack": 29.99,
    "Water bottle": 12.00
}
updated={}

for key,value in products.items():
    updated[key]=value+value*10/100
print(updated)
