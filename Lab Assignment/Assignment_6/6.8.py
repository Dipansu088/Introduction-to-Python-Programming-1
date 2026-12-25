# Develop a Python program to invert a dictionary, swapping its keys and values.

d={'a':2,'b':3,'c':4,'d':1}
d1={}
for key,value in d.items():
    d1[value]=key
print(d1)