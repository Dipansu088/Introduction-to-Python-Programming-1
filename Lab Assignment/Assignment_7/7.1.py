# Input a positive integer and find the reverse of the number using recursion.

def reverse(n, rev=0):
    if n==0:
        return rev
    else:
        digit=n%10
        rev=rev*10+digit
        return reverse(n//10, rev)
    
n=54
result=reverse(n)
print(result)