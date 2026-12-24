# Initialize a list of tuples representing student records (roll_no, name, marks), display the details of students scoring above the class average.
l=[(1,'a',56),(2,'b',67),(3,'c',48),(4,'d',87),(5,'e',78)]
sum=0
for i in l:
    sum=sum+i[2]
avg=sum/len(l)

for i in l:
    if i[2]>avg:
        print(i)