# Use lambda with map() to calculate the length of every word in a list.

s=["Notebook", "Pen", "Backpack", "Water bottle"]
res=list(map(lambda x: len(x),s))
print(res)