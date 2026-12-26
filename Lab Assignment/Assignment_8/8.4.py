# In python create a class Employee with instance variables emp_id, name, and basic_salary. Implement the following methods:
# i.
# set_details() – initialize the instance variables.
# ii.
# calculate_hra() – calculates HRA as 20% of basic salary.
# iii.
# calculate_da() – calculates DA as 10% of basic salary.
# iv.
# calculate_gross_salary() – calculates the gross salary.
# v.
# display() – displays employee information and gross salary.

class Employee:
    def set_details(self, emp_id, name, basic_salary):
        self.emp_id=emp_id
        self.name=name
        self.basic_salary=basic_salary
        
    def calculate_hra(self):
        return self.basic_salary*20/100
    
    def calculate_da(self):
        return self.basic_salary*10/100
    
    def calculate_gross(self):
        return self.basic_salary+self.calculate_da()+self.calculate_hra()
    
    def display(self):
        print('Name: ',self.name)
        print('Emp ID: ',self.emp_id)
        print('Basic Salary: ',self.basic_salary)
        print('hra: ',self.calculate_hra())
        print('da: ',self.calculate_da())
        print('gross: ',self.calculate_gross())
    
s=Employee()
s.set_details(101, 'Dipansu', 60000)
s.display()