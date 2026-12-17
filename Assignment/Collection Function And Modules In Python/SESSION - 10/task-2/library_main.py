
from library_utils import issue_book, books_of

register = []

issue_book(register, "Rahul", "Python Basics", 10)
issue_book(register, "Rahul", "Django Guide", 12)
issue_book(register, "Priya", "Database Systems", 15)
issue_book(register, "Priya", "Learning SQL", 18)
issue_book(register, "Amit", "Web Development", 20)
members = ["Rahul", "Priya", "Amit"]

for member in members:
    print(member, ":", books_of(register, member))
