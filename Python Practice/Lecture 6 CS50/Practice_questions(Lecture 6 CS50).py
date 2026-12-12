#### 1. Guest list. Write a program that asks the user for names until they press Ctrl-D (EOF). 
# Append each name to guests.txt, one per line. 
# Use with, and make sure running the program twice doesn’t erase earlier names.

## When python terminal receives EOF (ctrl-D) as output it raises EOF error. 
## Ctrl + D = end of input
# So we can use try-except block to handle this error and break the loop when EOF is received.


# while True:
#     try:
#         name = input("Enter a name (press Ctrl-Z to finish): ")
#         with open("Practice_que.txt", "a") as file:
#             file.write(f"{name}" + "\n")
#     except EOFError:
#         break

# with open("Practice_que.txt", "r") as file:
#     for line in file:
#         print(f"Guest: {line.strip()}")  # Use strip() to remove any leading/trailing whitespace, including newlines

#### 2. Line counter. Prompt for a filename and print how many lines it has. 
# If the file doesn’t exist, print an error message instead of crashing (use try/except FileNotFoundError).

# filename = input("Enter the filename (with extension): ")
# try:
#     with open(filename, "r") as file:
#         line = 0
#         for line in range(len(filename)):
#             line += 1
#         print(f"The file '{filename}' has {line} lines.")

# except FileNotFoundError:
#     print(f"Error: The file '{filename}' does not exist.")


#### 3. Sorted names. 
# Read guests.txt from problem 1 and print the names in alphabetical order, with no blank lines and no trailing \n characters. 
# (Hint: sorted() and .rstrip().)

# with open("Practice_que.txt", "r") as file:
#     for line in sorted(file):
#         print(line.rstrip())  # Use rstrip() to remove any trailing whitespace, including newlines


#### 4. Word frequency. Read any text file and print how many times each word appears, most frequent first. 
# Convert words to lowercase and strip punctuation. (Hint: a dict plus sorted(..., key=..., reverse=True).)

# with open(r"C:\Users\VCI RG\OneDrive\Desktop\Python roadmap\Python Practice\Lecture 6 CS50\sample.txt", "r") as file:
#     word_count = {}
#     for line in file:
#         for chr in line:
#             if chr.isalpha():
#                 word = chr.lower()
#                 word_count.setdefault(word, 0) 
#                 if word in word_count:
#                     word_count[word] += 1
#                 else:
#                     continue

# for k,v in sorted(word_count.items(), key=lambda item: item[1], reverse=True):
#     print(f"{k}: {v}")


#### 5. Sort by length. Given words = ["python", "is", "a", "fun", "language"], 
# sort the list by word length. Do it twice: once with a named function as the key, and once with a lambda.

# words = ["python", "is", "a", "fun", "language"]

# def sort_by_length(word):
#     return len(word)

# sorted_words = sorted(words, key=sort_by_length)
# print("Sorted by length (named function):", sorted_words)

# sorted_words_lambda = sorted(words, key=lambda word: len(word))
# print("Sorted by length (lambda):", sorted_words_lambda)

#### Multi-criteria sort. Given this list of dicts, sort by score descending, breaking ties by name ascending:

# students = [
#     {"name": "Asha", "score": 90},
#     {"name": "Ravi", "score": 85},
#     {"name": "Meera", "score": 90},
#     {"name": "Kabir", "score": 85},
# ]

# student_list = sorted(students, key= lambda s: s["score"], reverse= True )
# print(student_list)
   

#### Part 3 CSV reader
# For these, create students.csv:
# name,house
# Hermione,Gryffindor
# Harry,Gryffindor
# Ron,Gryffindor
# Draco,Slytherin
# Luna,Ravenclaw



# with open("students.csv","a") as f:
#     while True:
#         name = input("Enter name (n to quit):")
#         if name == "n":
#             f.close()
#             break
#         house = input("Enter house (n to quit):")
#         if name == "n":
#             f.close()
#             break
#         f.write(f"{name},{house}\n")
# import csv

# import csv
# with open("students_I.csv", "a") as f:
#     reader = csv.DictReader(f)
#     while True:
#         name = input("Enter name (n to exit):")
#         if name == "n":
#              f.close()
#              break
#         house = input("Enter house (n to exit):")
#         if name == "n":
#             f.close()
#             break
#         f.write(f"{name},{house}\n")
# with open("students_I.csv", "r") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(f"{row["name"]}, {row["home"]}")

# 7. Manual parsing. Without the csv library, read students.csv and print <name> is in <house>. 
# Then redo it with csv.reader. Note what changes if a name were "Potter, Harry" (a comma inside quotes).

# with open("students_I.csv","r") as f:
#     for line in f:
#          row = line.strip().split(",")  # Use strip() to remove any leading/trailing whitespace, including newlines
#          print(row[0] + " is in " + row[1])
# import csv 

# with open("students_I.csv","r") as f:
#     reader = csv.reader(f)
#     for line in reader:
#         print(line[0]+ " is in " + line[1])


#### 8. House count. 
# Using csv. DictReader, count how many students are in each house and print the totals.
# import csv

# with open("students_I.csv","r") as f:
#     d = {}
#     reader = csv.DictReader(f)
#     for line in f:
#         row = line.strip().split(",")
#         d.setdefault(row[1],0)
#         if row[1] in d:
#             d[row[1]] +=1
        
# print(d)    

# 9. Sorted export. 
# Read students.csv and write a new file, sorted.csv, with students sorted by name, using csv.DictWriter. It should include the header row.
# import csv
# d = {}
# with open("students_I.csv", "r") as f:
#     reader = csv.DictReader(f)

#     for line in reader:
#         d.setdefault(line["name"],line["home"])

# d = sorted(d)
# print(d)

# with open("student_new.csv", "a") as f:
#     f.write(str(d))
#     f.close()

#### 10. Add a column. 
# Read students.csv and write students_with_id.csv that adds an id column (1, 2, 3, …) using csv.writer.

# import csv

# with open("students.csv", newline="") as infile, \
#      open("students_with_id.csv", "w", newline="") as outfile:

# # "\" tells the code that line is not finished, line continuation chr i.e statement isnt finished keep reading next line
# # can also write as shown in example below:
# # with (
# #     open("students.csv", newline="") as infile,
# #     open("students_with_id.csv", "w", newline="") as outfile,
# # ):

#     reader = csv.reader(infile)
#     writer = csv.writer(outfile)

#     # Handle the header row separately
#     header = next(reader) # reads first row and adds id in it
#  # If I write next(reader) the code will read next row that is row 2 

#     writer.writerow(["id"] + header) 
   
#     # Number each remaining row, starting at 1
#     for i, row in enumerate(reader, start=1): # enumerate handles counter and row 
#         writer.writerow([i] + row)


#### 14. Mini grade book. Create a CSV with name,math,science,english. Write a program that:
# reads it with DictReader,
# computes each student's average,
# writes report.csv with columns name,average,grade (A ≥ 90, B ≥ 80, C ≥ 70, else D),
# sorts the report by average, highest first.

import csv 

# inf = [
#     ["name","math","science", "english"],
#     ["Goro", 80, 87, 90],
#     ["Disha", 65, 98, 84],
#     ["Nandini", 68, 98, 63],
#     ["Amairaa", 68, 98, 87]
# ]
# for i in inf:
#     print()
#     for k in i:
#         print(k, end = " ")

    

# with open("student_grade.csv", "w", newline="") as f:
#     w = csv.DictWriter(f, fieldnames=["name", "math", "science", "english"])
#     w.writeheader()
#     w.writerows([{"name": "Goro", "math": 80, "science": 87, "english": 90}, 
#                  {"name": "Disha", "math": 65, "science": 98, "english": 84}, 
#                  {"name": "Nandini", "math": 68, "science": 98, "english": 63},
#                  {"name": "Amairaa", "math": 68, "science": 98, "english": 87}])

    

# marks = {}
# average_d = {}
# with open("student_grade.csv", "r") as f,\
#     open("report.csv","w", newline="") as r:

#     reader = csv.DictReader(f)
#     for line in reader:
#         marks.setdefault(line["name"],{line["math"], line["science"], line["english"]})
#     for k,v in marks.items():
#         average = 0
#         for i in v:
#             average +=int(i)
#         print(f"{k} average marks is: {average/3}")
#         average_d.setdefault(k,(average/3))

#     reader_r = csv.DictReader(r)
#     w = csv.DictWriter(r, fieldnames=["name", "average", "grade", "english"])
#     w.writeheader()
#     w.writerows([{"name": "Goro", "average": 85.6, "grade": "A"}, 
#                  {"name": "Disha", "average": 82.3, "grade": "A"}, 
#                  {"name": "Nandini", "average": 76.3, "grade": "A"},
#                 {"name": "Amairaa", "average": 84.3, "grade": "A"}])


with open("report.csv", "r") as f:
    reader_r = csv.DictReader(f)
    sorted_r = sorted(reader_r, key= lambda x : x["average"], reverse= True)

print(sorted_r)
    
# print(average_d)



# #print(marks)
# def average(m,s,e):
#     return ((m+s+e) / 3 )

