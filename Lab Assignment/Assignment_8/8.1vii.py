# Accept a student's name and marks from the user and append the information into the existing file “college.txt”

with open('D:\MCA-ITER\Introduction-to-Python-Programming-1\Lab Assignment\Assignment_8\college.txt','a') as f:
    name='Aadhya'
    mark='97'
    f.write(name)
    f.write(mark)