# Write a recursive function to find the GCD of two integers.

def gcd(a,b):
    if b==0:
        return a
    else:
        return gcd(b,a%b)
print(gcd(12,18))