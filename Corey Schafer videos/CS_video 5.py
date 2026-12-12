# Video 6 
# Getter,setter ad deleter 

class Employee:

# Inside of employee class we create a special init method 
# here self is instance, 
# it is same like creating a instance variable, but we dont have to do it manually now 
# When we call class we just have to pass all variables defined 


    def __init__(self,first,last,pay): # we can create email using first and last name
        self.first = first 
        self.last = last 
        self.pay = pay
        #self.email = first + "." + last + "@gmail.com"
        self.fn = first  + ' ' +  last 

    @property # to access method like attribute as defined above in self 
    def email(self):
        print(self.first + "." + self.last + "@gmail.com")

emp_1 = Employee("John", "Smith",50000)

emp_1.email

emp_1.first = "Jim"

emp_1.email