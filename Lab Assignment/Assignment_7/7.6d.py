# Use lambda with filter() to extract numbers divisible by both 3 and 5.

numbers = [10, 20, 30, 40, 50]
res=list(filter(lambda x: x%3==0 and x%5==0, numbers))
print(res)