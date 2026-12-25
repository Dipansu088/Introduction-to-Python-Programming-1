# Use lambda with map() to add 10 to every element in a list.

numbers = [10, 20, 30, 40, 50]
result=list(map(lambda x:x+10,numbers))
print(result)