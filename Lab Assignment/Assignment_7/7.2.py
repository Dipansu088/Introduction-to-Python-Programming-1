# Develop a recursive Python function to calculate the sum of all digits of a given positive integer.

def sumD(n):
    if n==0:
        return 0
    else:
        return n%10+sumD(n//10)
    
print(sumD(55))