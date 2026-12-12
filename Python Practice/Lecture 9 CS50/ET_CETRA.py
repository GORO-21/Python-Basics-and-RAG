# In this lecture we focus on what more we can do with python 
# Some extra features of python 

### For instance in python data type there is set 
### set is used to automatically filter out duplicate 

# students = [
#     { "name":"Hermoine", "house" : "Gryffindor"},
#     {"name":"Harry", "house": "Gryffindor"},
#     {"name": "Ron", "house": "Gryffindor"},
#     {"name": "Draco", "house":"Slytherin"},
#     {"name": "Padma", "house": "Ravenclaw"}
#             ]
# house = []
# for student in students:
#     if student["house"] not in house:
#         house.append(student["house"])

# print(house)

# ## Now we use set()
# houses = set()
# for student in students:
#     houses.add(student["house"])

# for house in sorted(houses):
#     print(house)


#### Problem- Global variable 
# balance = 0 

# def main():
#     print("Balance:", balance)
#     deposit()
#     withdraw()
#     print("The new balance amount is:", balance)
    

# def deposit():
#     global balance
#     d = int(input("Enter amount to add:"))
#     balance+=d


# def withdraw():
#     global balance
#     w = int(input("Enter amount to withdraw: "))
#     if w > balance:
#         print("Can not complete task as withdraw amount is greater than balance amount")

#     else:
#         balance-= w

# main()


### coding bank balance with OOP

# class Account:
#     def __init__(self, balance=0):
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print("The new balance is:", self.balance)

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Can't perform action")
#         else:
#             self.balance -= amount
#             print("The new balance is:", self.balance)

#     def show_balance(self):
#         print("Current balance is:", self.balance)


# def main():
#     a = Account(0)
#     x = input("Enter action (deposit, withdraw or balance): ")

#     if x == "deposit":
#         amount = int(input("Enter amount to deposit: "))
#         a.deposit(amount)
#     elif x == "withdraw":
#         amount = int(input("Enter amount to withdraw: "))
#         a.withdraw(amount)
#     elif x == "balance":
#         a.show_balance()
#     else:
#         print("Invalid action")


# if __name__ == "__main__":
#     main()

#### Meow program using OOP 

# class Cat:
#     meow = 3

#     def cat_meow(self):
#         for _ in range(Cat.meow):
#             print("meow")

# cat = Cat()
# cat.cat_meow()

#### Type hints using mypy program
# def meow(n) -> None:
#     for _ in range(n):
#         print("meow")

# number = int(input("Number: "))
# meows = meow(number)
# print(meows)

#### Unpacking 

# first,last = input("Whats your name: ").split(" ")
# print(f"hello, {first}")

### * unpacks 

# def total(galleons,sickles,knuts):
#     return (galleons * 17 + sickles) * 29 + knuts

# coins = [100,25,50]

# print(total(*coins), "Knuts")

#### args and kargs

# def f(*args,**kargs): 
# # takes variable arguments, can use different name, takes arguments and key word arguments
# # kwargs takes automatic dictionary

#     print("Passed arguments:", args)

# f(100,50,20) # we can pass n variables and function will not show error 

def f(*args,**kargs): 
# takes variable arguments, can use different name, takes arguments and key word arguments
# kwargs takes automatic dictionary

    print("Passed arguments:", kargs)

f(galleons = 100,sickels = 50,knuts = 20) # we can pass n variables and function will not show error 



