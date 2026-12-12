# Basic classes and Objects 

## Create a Student class with attributes name, roll_no, and marks. 
# Add a method that prints the student's details.

# class Student:
#     def __init__(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks

#     def display(self):
#         print(f"Name: {self.name}")
#         print(f"Roll No: {self.roll_no}")
#         print(f"Marks: {self.marks}")


# def main():
#     name = input("Enter name of student: ")
#     roll_no = int(input("Enter roll no.: "))
#     marks = int(input("Enter marks obtained: "))

#     s1 = Student(name, roll_no, marks)
#     s1.display()

# main()

#### Create a Rectangle class with length and width. Add methods area() and perimeter().

# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

#     def perimeter(self):
#         return 2 * (self.length + self.width)


# def main():
#     l = int(input("Enter length: "))
#     w = int(input("Enter width: "))

#     r = Rectangle(l, w)
#     print("The area of rectangle is:", r.area())
#     print("The perimeter of rectangle is:", r.perimeter())

# main()

#### Write a Circle class that takes a radius and computes area and circumference.
# #  Keep a class variable for pi.

# class Circle:
#     def __init__(self,radius):
#         self.pi = 3.14 
#         self.radius = radius
    
#     def area(self):
#         return self.pi * ((self.radius)**2)

#     def circumference(self):
#         return 2 * self.pi * self.radius

# def main():
#     r = int(input("Enter radius: "))
#     c = Circle(r)
#     print("The area of circle is:", c.area())
#     print("The perimeter of circle is: ", c.circumference())

# main()



