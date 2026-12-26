# In python create a class Counter that maintains a class variable count to track the number of objects created. Write appropriate methods to perform the following tasks
# i.
# Initialize the counter using the constructor.
# ii.
# Increment the class variable whenever a new object is created.
# iii.
# Define a method to display the total number of objects created.
# iv.
# Demonstrate the difference between class variables and instance variables.

class Counter:
    count=0
    def __init__(self,name):
        self.name=name
        Counter.count+=1
    def display(self):
        print('No. of instances created: ',Counter.count)
        
o1=Counter('o1')
o2=Counter('o2')
o3=Counter('o3')

o1.display()

        