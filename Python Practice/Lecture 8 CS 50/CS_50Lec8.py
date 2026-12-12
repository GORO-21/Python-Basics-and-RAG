## This lec focuses on OOP (Object oriented programming)

# OP makes larger programs easier to organize, reuse, and maintain, since related data 
# and logic live together and can be extended without rewriting existing code.

### lets write a program which has functions 

# def main():
#     name = get_name()
#     age = get_age()
#     print(f"{name} is {age} years old")

# def get_name():
#     name = input("Enter name:")
#     return name

# def get_age():
#     age = int(input("Enter age:"))
#     return age

# if __name__ =="__main__":

#     main()


# #### Different way of writing program above:

# def main():
#     name,age = get_info()
#     print(f"{name} is {age} years old")

# def get_info():
#     name = input("Enter name:")
#     age = int(input("Enter age:"))
#     return name,age # here we return tuple (name,age) to return list [name,age]

# if __name__ =="__main__":

#     main()

### We return dict 
# def main():
#     student = get_student()
#     print(f"{student['name']} is {student['age'] } years old")

# def get_student():
#     student = {}
#     student["name"]= input("Enter name:")
#     student["age"] = int(input("Enter age:"))
#     # or
#     # we can write in different form
#     # return {"name: name, "house: house""}
#     return student


# if __name__ =="__main__":
#     main()

### Now we write with class:
### Class in python is blueprint for creating objects. It bundles together data and behavior into single unit 
### In class we can define multiple functions, call class by storing it into variable and call functions defined by using variable.func()
### We create class by class keyword, anytime we use class, we create objects (OOP)
### class is mold and what comes out of mold is object 
### classes comes with methods

# class Student:
#     def __init__(self,name,age): ## Special initialisation method
#         # Class is just defined to make coding easier to read and organize
#         # eg:
#         # def __init__(self, name, house):
#         # if house not in ["Gryffindor", "Slytherin", "Hufflepuff", "Ravenclaw"]:
#         # raise ValueError("Invalid house")
#         # self.name = name
#         # self.house = house


#         self.name = name # instance variable which stores name
#         self.age = age # instance variable which stores age 
#         # Name and age in def function are temporary dependeing on the input passed,
#         # they disappear as soon as function finishes 

# def main():
#     student = get_students()
#     print(f"{student.name} is {student.age} years old")


# def get_students():
#     name = input("Enter name:")
#     age = int(input("Enter age:"))
#     student = Student(name,age)
#     # constructor call - student line of code constructs student object for me 
#     # Student as mold and we can make different house from mold (different colour,window)


#     return student 


#### OOp - has property attribute to prevent programmers from messing things up
####        - property is function in Python 
####        - eg: @decorator 

#### Example of OOP:

# class Hat:
#     def sort(self,name):
#         print(name,"is in", "some house")

# hat = Hat() # first we call class, then functions defined inside

# hat.sort("Harry")

#### In class we also have get method:
# class Student:
#     def __init__(self, name,house):
#         self.name = name 
#         self.house = house 
    
#     @classmethod
#     def get(cls):
#         name = input("Enter name: ")
#         house = input("Enter house: ")

#         return cls(name,house)

# def main():
#     student = Student.get()
#     print(f"{student.name} is in {student.house}" )

# if __name__ == "__main__":
#     main()


#### OOP - Inheritance 
#### Using inheritance can create class in heirarchial or inheritance pattern
#### This allows us to design class in hierarchial fashion whereby you can have one class inherit or borrow attributes (methods,variables) from another class if they have those in common 
#### Example: 
# class Wizard:
#     def __init__(self,name):
#         if not name:
#             raise ValueError("Missing name")
#         self.name = name 


#     ...

# class Student(Wizard): # student is going to inherit properties of wizard
#     def __init__(self,name, house):
#         super().__init__(name) # super allows us to inherit name defined in wizard class 
#         self.house = house 


#     ...

# class Teacher(Wizard): # teacher is going to inherit properties of wizard
#     def __init__(self, name, subject):
#         super().__init__(name) # super allows us to inherit name defined in wizard class
#         self.subject = subject


#     ...

# wizard = Wizard("Albus")
# student = Student("Harry", "Gryffindor")
# teacher = Teacher("Severus", "Defense against the Dark Arts")


#### Another example 

class Vault:
    def __init__(self,galleons = 0, sickles = 0, knuts = 0):
        self.galleons = galleons
        self.sickles = sickles 
        self.knuts = knuts 

    def __str__(self,):
        return f"{self.galleons}, {self.sickles}, {self.knuts}"

potter = Vault(100,50,25) 
# in class we did not define anything that will print or execute any function 
# So print potter will return location of stored variable 
# To avoid this we define __str__, so that location is not returned  

print(potter)