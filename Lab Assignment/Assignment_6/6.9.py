# Write a Python program to find the keys that are common to two dictionaries.

d1={'a':60,'b':75,'c':89,'d':79,'e':45}
d2={'a':2,'b':3,'x':4,'t':1}
for key,value in d1.items():
    if key in d2:
        print(key)
