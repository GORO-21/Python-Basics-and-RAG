## This python file has OOP 
## The file is made from Corey Schafer yt videos 

# Python OOP 1 
# THis video focuses on instance variable 

#### Lets consider the code given below, which does not have any
#### attributes or methods just have two different instances 

# class Employee:
#     pass # Class is a blueprint 

# # any instance we create using class we call it instance of class 

# emp_1 = Employee()
# emp_2 = Employee()

# print(emp_1)
# print(emp_2)
# # Above print function, prints two instances of employee and both being stored in different memory 

# ## Now we add some information about employee

# # Employee 1
# emp_1.first = "Goro"
# emp_1.last = "Rajput"
# emp_1.email = "goro.rajput@gmail.com"
# emp_1.pay = 50000

# # Employee 2 
# emp_2.first = "Test"
# emp_2.last = "User"
# emp_2.email = "Test.user@gmail.com"
# emp_2.pay = 60000

# print(emp_1.first)
# print(emp_2.first)

# Here we assigned information to instance variable which stores class variable
# We dont want to set this information maually everytime, its lost of code and prone to mistake 
# So to automatically create variables and storing information we use special init method so we dont have to do it maually everytime 

# class Employee:

# # Inside of employee class we create a special init method 
# # here self is instance, 
# # it is same like creating a instance variable, but we dont have to do it manually now 
# # When we call class we just have to pass all variables defined 


#     def __init__(self,first,last,pay): # we can create email using first and last name
#         self.first = first 
#         self.last = last 
#         self.pay = pay
#         self.email = first + "." + last + "@gmail.com"
#         self.fn = first  + ' ' +  last 

# emp_1 = Employee("Goro", "Rajput", 50000)
# emp_2 = Employee("Test", "User", 60000)

# print(emp_1)
# print(emp_2)

# print(emp_1.email)

# print(emp_1.fn)

# Here we dont have to manually define variables, we just defined instances we want in class, passed required variables and we got email 

#### Now we lets say we have to write full name without defining instance with self 
#### We create method inside class so that it prints or returns full name when called 
 

class Employee:
    def __init__(self,first,last,pay): # we can create email using first and last name
        self.first = first 
        self.last = last 
        self.pay = pay
        self.email = first + "." + last + "@gmail.com"

    def full_name(self): # we define self in function so that instance defined in init can be passed through this function 
        
        print(self.first + " " + self.last)


emp_1 = Employee("Goro", "Rajput", 50000)
emp_2 = Employee("Test", "User", 60000)

emp_1.full_name() # calling full name method will give full name after defining required variables 

print(Employee.full_name(emp_1)) # The method call above gets transformed into this statement 


#### In this video we learnt to create simple class, difference between class and instance of that class 
#### we also learnt to initialize class attributes and create method 



    


