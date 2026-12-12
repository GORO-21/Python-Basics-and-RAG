# Video 3 
# In this lecture we will learn about regular methods, class methods and static method

# Regular methods - regular methods in a class takes the instance as first argument also called as instance method, works on particular object
#                   so how can we change such that it takes class as first argument
#                   so we add decorator @classmethod at top 

# Regular method works with one objects data 
# class method works with class wide data - receive class as first argument rather than instance 
# static method helper logic related to class 

# class Employee:

#     num_of_emp = 0
#     raise_per = 1.04

#     def __init__(self,first,last,pay): # we can create email using first and last name
#         self.first = first 
#         self.last = last 
#         self.pay = pay
#         self.email = first + "." + last + "@gmail.com"

#         Employee.num_of_emp +=1 # increments employee number every time we call class 
        
#     def full_name(self): # we define self in function so that instance defined in init can be passed through this function 
        
#         print(self.first + " " + self.last)

    
#     def raise_amount(self):
#         self.pay = int(self.pay * self.raise_per ) # we can access class variable either by using self or class name (Employee)
#         print("The raise amount is:", self.pay) 

#     @classmethod

#     def set_raise_amount(cls,amount):
#         cls.raise_amt = amount


# emp_1 = Employee("Goro", "Rajput", 50000)
# emp_2 = Employee("Test", "User", 60000)

# emp_1.full_name() # calling full name method will give full name after defining required variables 

# # print(Employee.full_name(emp_1))

# # we can access class varaible from class name, instance variables defined 

# # print(Employee.raise_per)
# # print(emp_1.raise_per)
# # print(emp_2.raise_per)

# # we can print information of employee 1 with __dict__ 
# print(Employee.__dict__)
# print(emp_1.__dict__)

# # I want to change amount of raise inside class so we we use class method
# Employee.set_raise_amount(1.05)
# print(Employee.raise_amt)


## Example - "class method example"
## class method automatically pass class as first argument
## we have three employee information which are separated by "-"

# class Employee:

#     num_of_emp = 0
#     raise_per = 1.04

#     def __init__(self,first,last,pay): # we can create email using first and last name
#         self.first = first 
#         self.last = last 
#         self.pay = pay
#         self.email = first + "." + last + "@gmail.com"

#         Employee.num_of_emp +=1 # increments employee number every time we call class 
        
#     def full_name(self): # we define self in function so that instance defined in init can be passed through this function 
        
#         print(self.first + " " + self.last)

    
#     def raise_amount(self):
#         self.pay = int(self.pay * self.raise_per ) # we can access class variable either by using self or class name (Employee)
#         print("The raise amount is:", self.pay) 

#     @classmethod

#     def set_raise_amount(cls,amount):
#         cls.raise_amt = amount

#     @classmethod
#     def from_string(cls,emp_str):
#         first,last,pay = emp_str.split("-")
#         # print(first + " " + last + " " + "Pay is:" + " " + pay ) 
#         return cls(first,last,pay) # we can return class inside def function using class method, we use cls instead of Employee 
#         # we created this class method inside our original class to separate information with "-" 
#         # the function returns first, last and pay 
#         # when variable is called it returns the location of where variable is stored "new_emp_1"



# emp_str_1 = "John-Doe-70000"
# emp_str_2 = "Steve-Smith-30000"
# emp_str_3 = "Jane-Doe-90000"


# new_emp_1 = Employee.from_string(emp_str_1)
# print(new_emp_1)


#### static method 
#### regular method pass self, class method pass class (cls) 
#### static method does not pass anything automatically, they dont pass instance (self) or class (cls )

#### Example - lets say we want a simple function that takes in date and return whether or not its workday 
import datetime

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

    @classmethod

    def set_raise_amount(cls,amount):
        cls.raise_amt = amount

    @classmethod
    def from_string(cls,emp_str):
        first,last,pay = emp_str.split("-")
        # print(first + " " + last + " " + "Pay is:" + " " + pay ) 
        return cls(first,last,pay) # we can return class inside def function using class method, we use cls instead of Employee 
        # we created this class method inside our original class to separate information with "-" 
        # the function returns first, last and pay 
        # when variable is called it returns the location of where variable is stored "new_emp_1"


    @staticmethod 
    # static method dont take instance or class as first argument 
    # we pass argument that we want to work with 
    
    def is_workday(day):
        if day.weekday() == 5 or day.weekday == 6 :
            return print("Holiday") # can return False 
        return print("Weekday") # or can also return True

my_date = datetime.date(2026,11,27)

Employee.is_workday(my_date)

    



