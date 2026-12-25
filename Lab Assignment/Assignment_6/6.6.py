# Initialize two lists containing student names and their marks, create a list of tuples containing only students who scored above 75.

name=['a','b','c']
mark=[80,77,72]
new=[]
for i,j in zip(name, mark):
    if j>75:
        new.append((i,j))
print(new)