r"""
==================================================
第 02 课：面向对象基础：类与对象  |  OOP: Classes and Objects
菜单对应：menu.md 第 78 课
==================================================

【本课说明】
使用 `class` 定义类，使用类名加括号创建实例。类中的 `__init__` 会在实例创建时运行，用来初始化实例属性。

要区分两类名称：
- 类属性：由类本身共享，适合表示所有实例共同的信息
- 实例属性：写在 `self` 上，每个实例各自保存

【本课内容】
- class 语句
- `__init__` 初始化实例
- `self` 与实例属性
- 创建多个独立实例
- 类属性与实例数据的初步区别

【如何使用本文件】
1. 运行本文件：uv run python 02_Classes_and_Objects.py
2. 对照类定义和实例创建语句观察对象状态
3. 修改一个实例的属性，确认另一个实例不受影响
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `self` 代表当前实例，不是固定名字但必须作为实例方法的第一个参数
- `__init__` 的名字和参数位置必须准确
- 给 `self.title` 赋值才是在实例中保存属性
- 类定义不会自动创建实例，必须显式调用 `ClassName(...)`
"""


# ===== Learn 1: define a class =====
class Book:
    category = "reading material"

    def __init__(self, title: str, pages: int) -> None:
        self.title = title
        self.pages = pages
        self.language: str | None = None


first_book = Book("Python Basics", 240)
second_book = Book("Data Thinking", 180)

print(first_book.title, first_book.pages)
print(second_book.title, second_book.pages)
print(Book.category)
print(first_book.category)

# Each object has its own instance dictionary.
print(first_book.__dict__)
print(second_book.__dict__)

# ===== Practice 1 =====
# Define a Movie class with title: str and year: int instance attributes.
# Create one Movie object and print its attributes.
# Write your code below ↓


# ===== Learn 2: instances have independent state =====
first_book.pages = 250
print(first_book.pages)
print(second_book.pages)  # unchanged

# The attribute exists on both instances, but each instance stores its own value.
first_book.language = "English"
print(first_book.language)
print(second_book.language)  # None: the other instance was not changed

# ===== Practice 2 =====
# Create two Movie instances with different titles and years.
# Change the title of only the first movie and print both titles.
# Write your code below ↓


# ===== Learn 3: the class is a factory for instances =====
# Calling Book(...) creates a new object and runs Book.__init__ for it.
third_book = Book("Clean Code", 430)
print(type(third_book))
print(isinstance(third_book, Book))

# ===== Big Exercise: product objects =====
# Define a Product class with:
#   - name: str
#   - price: float
#   - stock: int
# Create two products and print their attributes.
# Change the stock of one product and prove the other product is unchanged.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   class Movie:
#       def __init__(self, title: str, year: int) -> None:
#           self.title = title
#           self.year = year
#   movie = Movie("The Matrix", 1999)
#   print(movie.title, movie.year)
# Practice 2:
#   first = Movie("Arrival", 2016)
#   second = Movie("Dune", 2021)
#   first.title = "Arrival (Updated)"
#   print(first.title)
#   print(second.title)
# Big Exercise:
#   class Product:
#       def __init__(self, name: str, price: float, stock: int) -> None:
#           self.name = name
#           self.price = price
#           self.stock = stock
#   pen = Product("Pen", 1.5, 10)
#   book = Product("Book", 12.0, 3)
#   pen.stock -= 1
#   print(pen.name, pen.price, pen.stock)
#   print(book.name, book.price, book.stock)
