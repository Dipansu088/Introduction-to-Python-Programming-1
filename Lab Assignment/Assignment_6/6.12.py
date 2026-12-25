# Given a string, develop a Python program to find the character with the maximum frequency using a dictionary. If multiple characters have the same frequency, display the character that appears first.

s="Hello, world!"
d={}

for i in s:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
        
max_char=''
max_count=0

for i in d:
    if d[i]>max_count:
        max_char=i
        max_count=d[i]
print(d)

print(f"Max character: {max_char}")
print(f"Max count: {max_count}")
