# Write a python program to find the maximum element in a list using lambda and reduce().

from functools import reduce
numbers = [10, 25, 5, 40, 15]
res=reduce(lambda x,y: x if x>y else y, numbers)
print(res)