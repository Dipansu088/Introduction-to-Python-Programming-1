# Develop a Python program to group words in a list according to their lengths using a dictionary.

words = ['apple', 'bat', 'cat', 'mango', 'dog', 'kiwi']
d={}
for i in words:
    length=len(i)
    
    if length in d:
        d[length].append(i)
    else:
        d[length]=[i]
print(d)