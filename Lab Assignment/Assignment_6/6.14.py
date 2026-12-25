# Given two lists, one containing product names and another containing their prices, create a dictionary using the zip() function. Identify the product with the second-highest price.

product_names = ["Notebook", "Pen", "Backpack", "Water bottle"]
prices = [3.50, 1.25, 29.99, 12.00]
d=dict(zip(product_names, prices))
print(d)
p=sorted(prices, reverse=True)
second=p[1]
for i in d:
    if d[i]==second:
        print("second: ",i)
