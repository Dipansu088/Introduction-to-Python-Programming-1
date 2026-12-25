# Read and display the first 5 characters of the content of the file. (read(5))

with open('D:\MCA-ITER\Introduction-to-Python-Programming-1\Lab Assignment\Assignment_8\college.txt','r') as f:
    d=f.read(5)
    print(d)