r"""
==================================================
第 05 课：面向对象基础：实例属性与类属性  |  OOP: Instance and Class Attributes
菜单对应：menu.md 第 81 课
==================================================

【本课说明】
实例属性属于某一个对象；类属性属于类，可以被所有实例读取。

查找一个属性时，Python 通常先看实例，再看类。如果给某个实例赋值同名属性，它会遮蔽类属性，但不会修改类属性本身。

【本课内容】
- 实例属性
- 类属性
- 属性查找顺序
- 实例属性遮蔽类属性
- 可变类属性的常见陷阱

【如何使用本文件】
1. 运行本文件：uv run python 05_Instance_and_Class_Attributes.py
2. 预测 `Employee.company`、`alice.company` 和 `bob.company` 的值
3. 观察类属性和实例属性的修改范围
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 共享常量适合做类属性，个人状态应该放在实例属性
- `self.items = []` 与类体中的 `items = []` 影响范围不同
- 给实例同名赋值通常是遮蔽类属性，不是修改类属性
- 不要用可变类属性保存每个实例自己的列表或字典
"""


# ===== Learn 1: shared class data and individual instance data =====
class Employee:
    company = "Python Academy"
    employee_count = 0

    def __init__(self, name: str, role: str) -> None:
        self.name = name
        self.role = role
        Employee.employee_count += 1


alice = Employee("Alice", "Teacher")
bob = Employee("Bob", "Assistant")
print(Employee.company)
print(alice.company)
print(bob.company)
print(Employee.employee_count)

# ===== Practice 1 =====
# Define a Pet class with the class attribute species = "animal" and the
# instance attribute name. Create two pets and print the shared species and
# each individual name.
# Write your code below ↓


# ===== Learn 2: instance attributes can shadow class attributes =====
alice.company = "Independent School"
print(alice.company)  # instance value
print(bob.company)  # class value
print(Employee.company)  # class value is unchanged

# ===== Practice 2 =====
# Change the species attribute of only the first Pet instance to "cat".
# Print the species of both pets and Pet.species to show the lookup result.
# Write your code below ↓


# ===== Learn 3: avoid mutable class attributes for instance state =====
# Unsafe pattern (kept as comments):
# class BadTeam:
#     members = []
#
# Safe pattern: create a new list inside __init__ for every instance.
class Team:
    def __init__(self, name: str) -> None:
        self.name = name
        self.members: list[str] = []

    def add_member(self, member: str) -> None:
        self.members.append(member)


first_team = Team("Red")
second_team = Team("Blue")
first_team.add_member("Alice")
print(first_team.members)
print(second_team.members)

# ===== Big Exercise: library attributes =====
# Define a Library class with:
#   - class attribute category = "public library"
#   - instance attributes name and books: list[str]
#   - add_book(book: str) -> None
# Create two libraries, add a book to only one, and prove their book lists
# are independent. Also demonstrate reading category from the class and
# from an instance.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   class Pet:
#       species = "animal"
#       def __init__(self, name: str) -> None:
#           self.name = name
#   cat = Pet("Mimi")
#   dog = Pet("Rex")
#   print(Pet.species, cat.name, dog.name)
# Practice 2:
#   cat.species = "cat"
#   print(cat.species)
#   print(dog.species)
#   print(Pet.species)
# Big Exercise:
#   class Library:
#       category = "public library"
#       def __init__(self, name: str) -> None:
#           self.name = name
#           self.books: list[str] = []
#       def add_book(self, book: str) -> None:
#           self.books.append(book)
#   first = Library("Central")
#   second = Library("Riverside")
#   first.add_book("Python")
#   print(first.category, second.category)
#   print(first.books)
#   print(second.books)
