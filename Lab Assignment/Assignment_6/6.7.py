# Create a dictionary containing student names and marks, create a new dictionary containing only students who scored above 75.

dict={'a':60,'b':75,'c':89,'d':79,'e':45}
dict1={}
for i,j in dict.items():
    if j>75:
        dict1[i]=j
print(dict1)