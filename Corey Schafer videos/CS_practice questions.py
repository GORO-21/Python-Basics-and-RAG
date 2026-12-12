"""
Python OOP practice: six exercises, easiest first.

How to use:
  1. Replace each `pass` with your code (add more methods as needed).
  2. Run:  python oop_practice.py
  3. Fix whatever shows TODO or FAIL.
"""


# 1. Classes and instances
# Book(title, author, pages) stores all three.
# describe() returns "<title> by <author>"
class Book:
    def __init__(self,title,author,pages):
        self.title = title
        self.author = author 
        self.pages = pages 

    def describe(self):
        print(f" {self.title} by {self.author}")

book = Book("Book Title", "Goro Rajput", 50)
print(book.describe())
    


# 2. Class variables
# Player(name) starts with score = 0.
# Player.count tracks how many players have been created.
# Player.bonus = 10 is shared by all players.
# win() adds the bonus to score. Changing one player's bonus
# (p.bonus = 50) must affect only that player.

class Player:
    playercount = []

    def __init__(self,score, ):
        pass


# 3. Class methods and static methods
# Date(year, month, day) stores all three.
# Date.from_string("2025-03-09") is an alternative constructor.
# Date.is_leap(year) is a static method returning True or False.
import datetime
class Date:
    def __init__(self,year,month,day):
        self.year = year
        self.month = month
        self.day = day 
    @classmethod
    def from_string(cls,emp_str):
        year,month,day = emp_str.split("-")
        return cls(year,month,day)

    @staticmethod
    def is_leap(year):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return True 
        return False 

my_date = (2026-10-25)

print(Date.is_leap(my_date))






# 4. Inheritance
# Vehicle(brand, wheels); info() returns "<brand> with <wheels> wheels"
# Car(brand, doors) always has 4 wheels. Use super().
# Car's info() returns the parent's text plus " and <doors> doors"

class Vehicle:
    def __init__(self,brand,wheels):
        self.brand = brand 
        self.wheels = wheels 

    def info(self):
        print(f"The <{self.brand}> with <{self.wheels}>")
        

class Car(Vehicle):
    def __init__(self,brand,wheels,doors):
        super().__init__(brand,wheels)
        self.doors = doors 

    def info_car(self):
        print(f"{self.brand} with {self.doors} always has 4 wheels")

# 5. Special (dunder) methods
# Playlist(name, songs=None), where songs is a list of strings.
# len(p) gives the number of songs.
# p1 + p2 returns a NEW Playlist named "<name1> & <name2>".
# repr(p) returns "Playlist('<name>', <songs list>)"
# str(p) returns "<name> (<n> songs)"
class Playlist:
    pass


# 6. Property decorators
# Temperature(celsius) has a readable and writable .celsius
# .fahrenheit can be read and set, and stays in sync with .celsius
# Setting celsius below -273.15 raises ValueError,
# including when the object is first created.
class Temperature:
    pass


# ---------- Checks (no need to edit below this line) ----------

# def check_book():
#     b = Book("Dune", "Herbert", 412)
#     assert (b.title, b.author, b.pages) == ("Dune", "Herbert", 412)
#     assert b.describe() == "Dune by Herbert"


# def check_player():
#     start = Player.count
#     a, b = Player("A"), Player("B")
#     assert Player.count == start + 2, "count is wrong"
#     assert (a.name, a.score, Player.bonus) == ("A", 0, 10)
#     a.bonus = 50
#     a.win()
#     b.win()
#     assert (a.score, b.score) == (50, 10), "scores are wrong"


# def check_date():
#     d = Date.from_string("2025-03-09")
#     assert isinstance(d, Date)
#     assert (d.year, d.month, d.day) == (2025, 3, 9), "use integers"
#     assert Date.is_leap(2024) and Date.is_leap(2000)
#     assert not Date.is_leap(2025) and not Date.is_leap(1900)


# def check_car():
#     assert Vehicle("Hero", 2).info() == "Hero with 2 wheels"
#     c = Car("Tata", 5)
#     assert isinstance(c, Vehicle)
#     assert c.info() == "Tata with 4 wheels and 5 doors"


# def check_playlist():
#     a, b = Playlist("Gym", ["x", "y"]), Playlist("Chill", ["z"])
#     c = a + b
#     assert (len(a), len(b), len(c)) == (2, 1, 3)
#     assert str(c) == "Gym & Chill (3 songs)"
#     assert repr(b) == "Playlist('Chill', ['z'])"
#     d, e = Playlist("D"), Playlist("E")
#     assert len(d) == 0 and d.songs is not e.songs, "shared default list"


# def check_temperature():
#     t = Temperature(100)
#     assert t.celsius == 100 and t.fahrenheit == 212
#     t.fahrenheit = 32
#     assert t.celsius == 0
#     t.celsius = 10
#     assert t.fahrenheit == 50
#     for action in (lambda: Temperature(-300),
#                    lambda: setattr(t, "celsius", -300)):
#         try:
#             action()
#         except ValueError:
#             pass
#         else:
#             raise AssertionError("expected ValueError")


# if __name__ == "__main__":
#     checks = [check_book, check_player, check_date,
#               check_car, check_playlist, check_temperature]
#     passed = 0
#     for number, check in enumerate(checks, 1):
#         try:
#             check()
#         except AssertionError as error:
#             print(f"{number}. FAIL  {error or 'wrong result'}")
#         except Exception as error:
#             print(f"{number}. TODO  {type(error).__name__}: {error}")
#         else:
#             passed += 1
#             print(f"{number}. PASS")
#     print(f"\n{passed}/{len(checks)} passed")