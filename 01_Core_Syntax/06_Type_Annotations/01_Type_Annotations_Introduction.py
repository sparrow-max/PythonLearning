r"""
==================================================
第 01 课：类型注解：介绍  |  Type Annotations: Introduction
菜单对应：menu.md 第 71 课
==================================================

【本课说明】
类型注解（type annotation）是写在变量名、参数名或返回值旁边的类型说明。
它主要服务于阅读代码、IDE 提示和静态类型检查器，不会自动把数据转换成目标类型，也不会在运行时强制阻止所有错误。

本课先学习变量和容器的类型注解。函数参数和返回值的注解会在下一课集中学习。

【本课内容】
- 基本变量注解：str、int、float、bool
- 容器注解：list、tuple、set、dict
- 联合类型与 None
- 简单类型别名
- 注解与运行时类型检查的区别

【如何使用本文件】
1. 运行本文件：uv run python 01_Type_Annotations_Introduction.py
2. 先观察冒号后面的类型说明，再运行代码查看实际值
3. 完成每个 Practice 后，再对照底部的 Reference Answers
4. 注意：注解不会替你完成 int()、float() 等类型转换
5. 独立完成 Big Exercise 后，再运行整份文件

【易错提醒】
- `price: float = 12.5` 是注解加赋值，不是类型转换
- `list[int]` 表示列表元素应为 int，不表示列表本身只有一个元素
- `str | None` 表示值可以是 str，也可以是 None
- 注解写错时，普通 Python 运行可能仍然成功；静态检查器才会报告问题
"""

import sys

import annotationlib

# ===== Learn 1: annotate simple values =====
# The annotation documents the intended type of each value.
username: str = "Alice"
age: int = 20
height: float = 1.68
is_active: bool = True

print(username, age, height, is_active)
# Python 3.14 uses annotationlib to read module-level annotation metadata.
print(annotationlib.get_annotations(sys.modules[__name__]))

# An annotation does not convert a value. Convert explicitly when necessary:
text_number = "42"
try:
    number: int = int(text_number)
except ValueError:
    number = 0
print(number)

# ===== Practice 1 =====
# Define these annotated variables:
#   product_name: str = "Notebook"
#   quantity: int = 3
#   unit_price: float = 12.5
#   in_stock: bool = True
# Print all four values.
# Write your code below ↓

product_name: str = "Notebook"
quantity: int = 3
unit_price: float = 12.5
in_stock: bool = True

print(product_name, quantity, unit_price, in_stock)

# ===== Learn 2: annotate containers =====
# The type inside brackets describes the element or value types.
scores: list[int] = [88, 92, 79]
tags: set[str] = {"python", "beginner"}

# About tuple, you should annotate each element separately,it bind the type to each element according to its position.
origin: tuple[float, float] = (0.0, 0.0)
prices_by_name: dict[str, float] = {"pen": 1.5, "book": 12.0}

print(scores)
print(tags)
print(origin)
print(prices_by_name)

# A collection annotation does not freeze the collection. This is still valid:
scores.append(95)
print(scores)

# ===== Practice 2 =====
# Define and print these annotated containers:
#   temperatures: list[float]
#   student: dict[str, str]
#   unique_ids: set[int]
#   location: tuple[int, int]
# Give each one at least two values.
# Write your code below ↓

temperatures: list[float] = [18.5, 21.0]
student: dict[str, str] = {"name": "Alice", "city": "Beijing"}
unique_ids: set[int] = {101, 102}
location: tuple[int, int] = (39, 116)

print(temperatures)
print(student)
print(unique_ids)
print(location)


# ===== Learn 3: unions, None, and aliases =====
# `|` means the value may have either type.
nickname: str | None = None
nickname = "coder"
print(nickname)

# A type alias gives a reusable name to a type expression.
type UserId = int | str
user_id: UserId = 1001
print(user_id)
user_id = "guest-1001"
print(user_id)

# The following mismatch is intentionally shown as a comment for a checker:
# age: int = "twenty"  # a static type checker should report this

# ===== Big Exercise: typed book record =====
# Create a small book record with these annotated variables:
#   title: str
#   pages: int
#   price: float
#   keywords: list[str]
#   details: dict[str, str]
#   isbn: str | None
# Give them realistic values and print every variable.
# Add one comment explaining that annotations document intent but do not
# perform runtime conversion or validation by themselves.
# Write your code below ↓

title: str
pages: int
price: float
keywords: list[str]
details: dict[str, str]
isbn: str | None

title = "Faust"
pages = 128
price = 19.9
keywords = ["faust", "literature"]
details = {"author": "Johann Wolfgang von Goethe"}
isbn = None

# These annotations document intent; they do not validate or convert values.
print(f"""
    Title: {title}
    Pages: {pages}
    Price: {price}
    Keywords: {keywords}
    Details: {details}
    ISBN: {isbn}
    """)
# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   product_name: str = "Notebook"
#   quantity: int = 3
#   unit_price: float = 12.5
#   in_stock: bool = True
#   print(product_name, quantity, unit_price, in_stock)
# Practice 2:
#   temperatures: list[float] = [18.5, 21.0]
#   student: dict[str, str] = {"name": "Alice", "city": "Beijing"}
#   unique_ids: set[int] = {101, 102}
#   location: tuple[int, int] = (39, 116)
#   print(temperatures, student, unique_ids, location)
# Big Exercise:
#   title: str = "Python Basics"
#   pages: int = 320
#   price: float = 29.9
#   keywords: list[str] = ["python", "syntax"]
#   details: dict[str, str] = {"author": "Alex", "language": "English"}
#   isbn: str | None = None
#   print(title, pages, price, keywords, details, isbn)
