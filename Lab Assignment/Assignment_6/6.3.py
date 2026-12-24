# Write a Python program to remove all occurrences of a given element from a tuple.

t=(1,2,3,3,3,4,5,6,7,7,8,9,9,9,10)
t1=()
n=3
for i in t:
    if i!=n:
        t1=t1+(i,)
print(t1)