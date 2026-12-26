# Count the number of lines present in the file.

with open('D:\MCA-ITER\Introduction-to-Python-Programming-1\Lab Assignment\Assignment_8\college.txt','r') as f:
    count=0
    for line in f:
        count+=1
print(count)