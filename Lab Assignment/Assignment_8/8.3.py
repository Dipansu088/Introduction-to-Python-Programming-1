# Write a python program to search for a particular word in the file created in Q2.

s='dipansu'
with open('file.txt','r') as f:
    d=f.read()
    if s in d:
        print('Found')