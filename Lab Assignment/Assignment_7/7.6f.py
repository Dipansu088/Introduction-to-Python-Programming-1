# Use lambda with filter() to extract strings starting with the letter 'A'.

s=["Apple", "Apricot", "Avocado", "Banana", "Blueberry", "Cherry"]
res=list(filter(lambda x: x.lower()[0]=='a',s))
print(res)