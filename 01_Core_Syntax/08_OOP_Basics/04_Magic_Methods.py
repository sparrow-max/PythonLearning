r"""
==================================================
第 04 课：面向对象基础：魔法方法  |  OOP: Magic Methods
菜单对应：menu.md 第 80 课
==================================================

【本课说明】
魔法方法（magic method）是形如 `__name__` 的特殊方法。它们通常由 Python 在特定语法或内置函数发生时自动调用。

例如：
- `str(obj)` 会尝试调用 `obj.__str__()`
- `repr(obj)` 会尝试调用 `obj.__repr__()`
- `len(obj)` 会调用 `obj.__len__()`
- `a == b` 会使用 `a.__eq__(b)`

魔法方法不是普通业务方法的替代品，而是让自定义对象自然地融入 Python 语法。

【本课内容】
- `__str__` 与 `__repr__`
- `__len__`
- `__eq__`
- 特殊方法的调用时机
- 为对象设计有用、稳定的文本表示

【如何使用本文件】
1. 运行本文件：uv run python 04_Magic_Methods.py
2. 对比直接打印对象、调用 str() 和调用 repr() 的结果
3. 观察 len() 与 == 如何触发对应的魔法方法
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `__str__` 面向普通用户，`__repr__` 更适合调试和开发者
- `__len__` 必须返回非负整数
- `__eq__` 要比较对象的关键状态，而不是比较无关的内存地址
- 不要把所有方法都写成魔法方法；普通业务行为应使用清晰的普通名称
"""


# ===== Learn 1: __str__ and __repr__ =====
class Point:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)


point = Point(2, 3)
print(str(point))
print(repr(point))
print(point)

# ===== Practice 1 =====
# Define a Book class with title: str and pages: int.
# Implement __str__ to return "Title (N pages)" and __repr__ to return a
# constructor-like string. Create a book and print it with str() and repr().
# Write your code below ↓


# ===== Learn 2: __len__ =====
class Playlist:
    def __init__(self, songs: list[str]) -> None:
        self.songs = songs

    def __len__(self) -> int:
        return len(self.songs)


playlist = Playlist(["Intro", "Focus", "Break"])
print(len(playlist))

# ===== Practice 2 =====
# Add __len__ to your Book class so len(book) returns the number of pages.
# Test it with the Book object from Practice 1.
# Write your code below ↓


# ===== Learn 3: __eq__ defines value equality =====
first = Point(1, 1)
second = Point(1, 1)
third = Point(2, 2)
print(first == second)
print(first == third)

# ===== Big Exercise: score object =====
# Define a Score class with player: str and points: int.
# Implement:
#   - __str__ returning "player: points"
#   - __repr__ returning a constructor-like string
#   - __eq__ comparing player and points
#   - __len__ returning points
# Create two equal scores and one different score. Demonstrate all methods.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1 and 2:
#   class Book:
#       def __init__(self, title: str, pages: int) -> None:
#           self.title = title
#           self.pages = pages
#       def __str__(self) -> str:
#           return f"{self.title} ({self.pages} pages)"
#       def __repr__(self) -> str:
#           return f"Book({self.title!r}, {self.pages!r})"
#       def __len__(self) -> int:
#           return self.pages
#   book = Book("Python", 200)
#   print(str(book))
#   print(repr(book))
#   print(len(book))
# Big Exercise:
#   class Score:
#       def __init__(self, player: str, points: int) -> None:
#           self.player = player
#           self.points = points
#       def __str__(self) -> str:
#           return f"{self.player}: {self.points}"
#       def __repr__(self) -> str:
#           return f"Score({self.player!r}, {self.points!r})"
#       def __eq__(self, other: object) -> bool:
#           return isinstance(other, Score) and (self.player, self.points) == (other.player, other.points)
#       def __len__(self) -> int:
#           return self.points
