# Use lambda with reduce() to calculate the sum of all elements in a list.
from functools import reduce
l = [3, 1, 29, 12]
res=reduce(lambda x,y: x+y, l)
print(res)