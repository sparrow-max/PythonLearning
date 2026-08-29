r"""
==================================================
第 01 课：函数基础：介绍  |  Functions: Introduction
菜单对应：menu.md 第 57 课
==================================================

【本课说明】
认识函数的作用：把一段有名字的操作保存起来，需要时重复调用。

【本课内容】
- 内置函数与自定义函数
- 函数调用
- 复用代码
- 函数让程序更容易组织

【如何使用本文件】
1. 运行本文件：uv run python 01_Function_Introduction.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 定义函数不会自动执行函数体
- 只有写出函数名加括号才是在调用
- 函数名应表达动作或用途
"""

# ===== Learn 1: built-in and custom functions =====
# Python already provides many built-in functions.
print(len("Python"))
print(sum([10, 20, 30]))


# We can create a function with def and call it by name.
def say_hello():
    print("Hello, Python!")


say_hello()
say_hello()  # reuse the same operation

# ===== Practice 1 =====
# Define a function named show_message that prints "Keep practicing!".
# Call it three times.
# Write your code below ↓

def show_message():
    print("Keep practicing!")

show_message()
show_message()
show_message()

# ===== Learn 2: why functions help =====
def print_separator():
    print("=" * 20)


print_separator()
print("Student Report")
print_separator()

# The function hides the implementation detail.
# If the separator changes, we only need to edit the function once.

# ===== Practice 2 =====
# Define print_title() that prints:
#   ----- Python Course -----
# Call it before and after printing "Lesson content".
# Write your code below ↓

def print_title():
    print("  ----- Python Course -----")

print_title()
print("Lesson content")
print_title()


# ===== Big Exercise: reusable greeting =====
# Define a function named greet_student that prints a small greeting card:
#   ====================
#   Welcome to Python!
#   ====================
# Call the function twice.
# Write your code below ↓

def greet_student():
    print("  ====================")
    print("  Welcome to Python!")
    print("  ====================")

greet_student()
greet_student()

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def show_message():
#       print("Keep practicing!")
#   show_message()
#   show_message()
#   show_message()
# Practice 2:
#   def print_title():
#       print("----- Python Course -----")
#   print_title()
#   print("Lesson content")
#   print_title()
# Big Exercise:
#   def greet_student():
#       print("====================")
#       print("Welcome to Python!")
#       print("====================")
#   greet_student()
#   greet_student()
