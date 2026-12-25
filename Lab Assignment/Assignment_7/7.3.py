# Write a recursive function to reverse a given string without using slicing or built-in reverse functions.

def reverse(s, i=0):
    if i==len(s):
        return ""
    else:
        return reverse(s,i+1)+s[i]


s='hello'
print(reverse(s))