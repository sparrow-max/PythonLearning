'''
==================================================
第 05 课：数据类型  |  Data Types
菜单对应：menu.md 第 13 课
==================================================

【本课说明】
认识 Python 的 5 种基础数据类型，学会用 type() 查看类型。
Python 是一个动态类型语言，变量的类型在运行时确定。

【本课内容】
- int 整数、float 浮点数、str 字符串、bool 布尔、NoneType 空值
- type() 查看任意数据的类型
- 字符串 “123” 与数字 123 是不同类型
- isinstance() 判断数据是否属于某类型

【如何使用本文件】
1. 运行本文件：uv run python 05_Data_Types.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 类型决定数据能做什么运算
- 带引号的都是字符串，包括 “False”
- isinstance(True, int) 返回 True（bool 是 int 的子类）
'''


# ===== Learn 1: int and float =====
age = 18
print(age, type(age))           # 18 <class 'int'>

price = 3.14
print(price, type(price))       # 3.14 <class 'float'>

# ===== Practice 1 =====
# Define your age (int) and height in meters (float), print both with type().
# Write your code below ↓

age = 21
height =1.75
print(age, type(age))
print(height, type(height))

# ===== Learn 2: str =====
name = "Alice"
print(name, type(name))         # Alice <class 'str'>
print(type("123"))              # str — quotes make it text, not a number

# ===== Practice 2 =====
# Print type() of "3.14" and 3.14. Why are they different?
# Write your code below ↓

print(type("3.14"), type(3.14))

# ===== Learn 3: bool and None =====
is_ok = True
print(is_ok, type(is_ok))       # True <class 'bool'>

nothing = None
print(nothing, type(nothing))   # None <class 'NoneType'>

# ===== Practice 3 =====
# Print the type of True, None, and "False".
# Think: why is "False" a str?
# Write your code below ↓
print(type(True), type(None), type("False"))

# ===== Learn 4: Same value, different type =====
a = "123"
b = 123
print(a, type(a))               # "123" is text
print(b, type(b))               # 123 is a number
# a + b would crash: str and int cannot be added directly

# ===== Learn 5: isinstance() — check the type of a value =====
# isinstance(value, type) -> True if value is that type, else False
print(isinstance(18, int))       # True
print(isinstance(3.14, float))   # True
print(isinstance("hi", str))     # True
print(isinstance(True, bool))    # True

# Pitfall: bool is a subclass of int, so True/False also count as int
print(isinstance(True, int))     # True (!)

# type() vs isinstance():
#   type(x) tells you the EXACT type
#   isinstance(x, T) answers "is x of type T (or a subclass)?"

# ===== Practice 4 =====
# 1. Check whether 3.14 is a float, print the result.
# 2. Check whether "123" is an int, print the result (think first!).
# Write your code below ↓
print(isinstance(3.14,float))
print(isinstance("123", int))

# ===== Big Exercise =====
# Define 4 variables: name (str), age (int), height (float), is_student (bool).
# Print all four values and their types.
# Write your code below ↓
name = "Alice"
age = 18
height = 1.75
is_student = True
print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   age = 18
#   height = 1.75
#   print(age, type(age))
#   print(height, type(height))
# Practice 2:
#   print(type("3.14"))    # <class 'str'>
#   print(type(3.14))      # <class 'float'>
# Practice 3:
#   print(type(True))      # <class 'bool'>
#   print(type(None))      # <class 'NoneType'>
#   print(type("False"))   # <class 'str'> — quoted text is a string
# Practice 4:
#   print(isinstance(3.14, float))   # True
#   print(isinstance("123", int))    # False — "123" is a str, not an int
# Big Exercise:
#   name = "Alice"
#   age = 18
#   height = 1.75
#   is_student = True
#   print(name, age, height, is_student)
#   print(type(name), type(age), type(height), type(is_student))
