# Video 2 
# In this file we will discuss about class variable 
# In last video we learnt about instance variable which are used for data that is unique to each instance (name,pay)
# class variable should be same for each instance 

# for class variable, lets consider example of raise amount given to employee each year. 
# raise amount will be same for each instances so it is good example of class variable 



class Employee:

    num_of_emp = 0
    raise_per = 1.04

    def __init__(self,first,last,pay): # we can create email using first and last name
        self.first = first 
        self.last = last 
        self.pay = pay
        self.email = first + "." + last + "@gmail.com"

        Employee.num_of_emp +=1 # increments employee number every time we call class 

    def full_name(self): # we define self in function so that instance defined in init can be passed through this function 
        
        print(self.first + " " + self.last)

    def raise_amount(self):
        self.pay = int(self.pay * self.raise_per ) # we can access class variable either by using self or class name (Employee)
        print("The raise amount is:", self.pay) 



emp_1 = Employee("Goro", "Rajput", 50000)
emp_2 = Employee("Test", "User", 60000)

emp_1.full_name() # calling full name method will give full name after defining required variables 

# print(Employee.full_name(emp_1))

# we can access class varaible from class name, instance variables defined 

# print(Employee.raise_per)
# print(emp_1.raise_per)
# print(emp_2.raise_per)

# we can print information of employee 1 with __dict__ 
print(Employee.__dict__)
print(emp_1.__dict__)

# Lets say we define emp 1 raise amount outside class 

emp_1.raise_per = 1.05 
# so when we call using __dict__, it searches within its own name space and returns values  