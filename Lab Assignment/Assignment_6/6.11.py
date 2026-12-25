# Develop a Python program to sort a dictionary based on its values in descending order without modifying the original dictionary.

d={'Notebook': 3.85, 'Pen': 1.375, 'Backpack': 32.989, 'Water bottle': 13.2}
d1=dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
print(d1)