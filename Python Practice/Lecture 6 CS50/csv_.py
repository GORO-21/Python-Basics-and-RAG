# # csv stands for comma separated values, a common data format used for storing tabular data. The csv module in Python provides functionality to read from and write to CSV files.
# # With text file we were just storing information. In csv, we store related information separated with comma (opens excel sheet)


# with open("csv_practice.csv", "a") as f:
#     while True:
#         x = input("enter name:")
#         y = input("enter age:")
#         f.write(f"{x} is {y} years old\n")
#         z = input("do you want to continue? (y/n): ")
#         if z == "n":
#             f.close()
#             break


# # with open("csv_practice.csv", "r") as f:
# #     for line in f:
# #         print(line.strip().split(","))  # Use strip() to remove any leading/trailing whitespace, including newlines
# #         # .split(",") will split the line into a list of values based on the comma delimiter

# # with open("csv_practice.csv", "r") as f:
# #     for line in f:
# #         row = line.strip().split(",")  # Use strip() to remove any leading/trailing whitespace, including newlines
# #         print(row)

# #### Code for just name and age in csv file
# with open("csv_practice_I.csv", "a") as f:
#     while True:
#         x = input("enter name:")
#         y = input("enter age:")
#         f.write(f"{x},{y}\n")
#         z = input("do you want to continue? (y/n): ")
#         if z == "n":
#             f.close()
#             break

# with open("csv_practice_I.csv", "r") as f:
#     for line in f:
#         row = line.strip().split(",")  # Use strip() to remove any leading/trailing whitespace, including newlines
#         print(f"{row[0]} is {row[1]} years old")  # Accessing the name and age from the list

#### For storing name and age in a variable

# names = []

# with open("csv_practice_I.csv", "r") as f:
#     for line in f:
#         row = line.strip().split(",")  # Use strip() to remove any leading/trailing whitespace, including newlines
#         names.append([row[0], row[1]])  # Store name and age as a list in the names list
# print("The list contains:", names)  # Print the list of names and ages

#### For creating a dictionary with name as key and age as value
# students = {}

# with open("csv_practice_I.csv", "r") as f:
#     for line in f:
#         row = line.strip().split(",")  # Use strip() to remove any leading/trailing whitespace, including newlines
#         students[row[0]] = row[1]  # Store name as key and age as value in the students dictionary
# print("The dictionary contains:", students)  # Print the dictionary of students


#### For creating a dict inside a list with name and age as key-value pairs
students = []

with open("csv_practice_I.csv", "r") as f:
    for line in f:
        row = line.strip().split(",")  # Use strip() to remove any leading/trailing whitespace, including newlines
        students.append({"name": row[0], "age": row[1]})  # Store name and age as a dictionary in the students list

print("The list of dictionaries contains:", students)  # Print the list of dictionaries of 

# def get_name(students):
#         return students["name"]  # Return the name of the student

# for student in sorted(students, key = get_name):
#     print(f"The name of student is {student['name']}")  # Print the name and age of each student in sorted order


#### Another way of writing the above code:
for student in sorted(students, key=lambda x: x["name"]):
    print(f"The name of student is {student['name']}")  # Print the name and age of each student in sorted order