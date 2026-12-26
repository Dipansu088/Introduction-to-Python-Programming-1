# Write a python program to create a file and write few lines onto it. Further, count the number of characters, words and lines present in the file and print with proper message.

with open('file.txt', 'r') as f:
    data=f.read()
    chars=len(data)
    words=len(data.split())
    lines=len(data.splitlines())
print("Characters: ",chars)
print('Words: ',words)
print('Lines: ',lines)