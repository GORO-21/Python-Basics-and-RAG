# Video 4 
# Inheritance 
# Inheritance allows us to inherit attributes from parent class 
# previously we have been working on employee class, now lets take another example for different types of employees 
# as shown in code below we already have name,salary and details defined for code
# for managers and other employees we can just inherit properties from Emplyees class 



import datetime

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


#     @staticmethod 
#     # static method dont take instance or class as first argument 
#     # we pass argument that we want to work with 
    
#     def is_workday(day):
#         if day.weekday() == 5 or day.weekday == 6 :
#             return print("Holiday") # can return False 
#         return print("Weekday") # or can also return True


# class Developer(Employee): # here we want to inherit from the employee class 
#     pass


# dev_1 = Employee("Goro","Rajput", 50000 )
# dev_2 = Employee("test", "user", 60000)

# Now we write information about developers 

# dev_1 = Developer("Goro","Rajput", 50000 )
# dev_2 = Developer("test", "user", 60000)

# print(dev_1.pay)
# print(dev_2.pay)
# dev_1.raise_amount() # Here the function defined in parent class is accesible to children class 

# print(help(Developer))


# print(dev_1.email)
# print(dev_2.email)

#### Lets say our developers want raise amount of 10%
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


#     @staticmethod 
#     # static method dont take instance or class as first argument 
#     # we pass argument that we want to work with 
    
#     def is_workday(day):
#         if day.weekday() == 5 or day.weekday == 6 :
#             return print("Holiday") # can return False 
#         return print("Weekday") # or can also return True


# class Developer(Employee): # here we want to inherit from the employee class

#     raise_per = 1.10
#     pass


# dev_1 = Developer("Goro","Rajput", 50000 )
# dev_2 = Developer("test", "user", 60000)

# print(dev_1.pay)
# print(dev_2.pay)
# dev_1.raise_amount() # Here the function defined in parent class is accesible to children class 
# # in this case we defined raise amount in developer class, developer will get raise of 10%


#### Now with developer information we want to pass programming language 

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


#     @staticmethod 
#     # static method dont take instance or class as first argument 
#     # we pass argument that we want to work with 
    
#     def is_workday(day):
#         if day.weekday() == 5 or day.weekday == 6 :
#             return print("Holiday") # can return False 
#         return print("Weekday") # or can also return True


# class Developer(Employee): # here we want to inherit from the employee class

#     raise_per = 1.10

#     def __init__(self, first, last, pay,prog_lang):
#         super().__init__(first, last, pay) # or can write Employee.__init__(first,last,pay)
#         self.prog_lang = prog_lang

#     def langauge(self):
#         print("The language used by programmer is:", self.prog_lang)
#     pass


# dev_1 = Developer("Goro","Rajput", 50000,"Python" )
# dev_2 = Developer("test", "user", 60000,"Java")

# dev_1.langauge()

# print(dev_1.pay)
# print(dev_2.pay)
# dev_1.raise_amount() # Here the function defined in parent class is accesible to children class 
# in this case we defined raise amount in developer class, developer will get raise of 10%

#### Similarly we create manager class 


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


class Developer(Employee): # here we want to inherit from the employee class

    raise_per = 1.10

    def __init__(self, first, last, pay,prog_lang):
        super().__init__(first, last, pay) # or can write Employee.__init__(first,last,pay)
        self.prog_lang = prog_lang

    def langauge(self):
        print("The language used by programmer is:", self.prog_lang)
    pass


class Manager(Employee):
    raise_per = 1.20 

    def __init__(self, first, last, pay,no_emp):
        super().__init__(first, last, pay)
        self.no_emp = no_emp

    def numb_emp(self):
        print(f"The number of employees working under {self.first} is {self.no_emp}")

man_1 = Manager("Goro", "Rajput", 50000, 50)

man_1.numb_emp()