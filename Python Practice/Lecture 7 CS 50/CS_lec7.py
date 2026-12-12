## CS 50 Lecture 7 
###  Regular expression 

# ""Regular expression""" also known as regex is a pattern to match on some kind of data
# Eg: if user typed email we want to validate if email is correct or not 
#  

## Lets write a program to validat if email is valid

# email = input("What's your email:").strip().lower()
# username,domain = email.split("@")

# if username and domain.endswith(".edu"):
#     print("valid")

# else:
#     print("Invalid")

## The code above is long for a simple task 
## we have lib called re to define,check and replace patterns
### One example of versatile function in re lib is search:
### re.search(pattern,string,flags = 0)

import re

email = input("What's your email:").strip()

if re.search("@",email):
    print("valid")

else:
    print("Invalid")




