# Given a tuple containing integers, create two separate tuples containing even and odd numbers.

t=tuple([x for x in range(20)])
print(t)
t1=tuple([x for x in t if x%2==0 ])
print(t1)
t2=tuple([x for x in t if x%2!=0])
print(t2)
 