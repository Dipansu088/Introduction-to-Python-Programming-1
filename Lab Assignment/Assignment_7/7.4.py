# Write a recursive function to determine whether a given string is a palindrome.

def palindrome(s):
    if len(s)<=1:
        return True
    else:
        if s[0]!=s[-1]:
            return False
        return palindrome(s[1:-1])

s='madam'
if palindrome(s):
    print('Palindrome')
else:
    print('Not')