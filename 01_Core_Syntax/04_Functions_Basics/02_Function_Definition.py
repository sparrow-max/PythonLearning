r"""
==================================================
第 02 课：函数基础：函数定义  |  Functions: Definition
菜单对应：menu.md 第 58 课
==================================================

【本课说明】
学习 def 语句的结构、缩进、函数体和调用时机。

【本课内容】
- def 定义函数
- 函数体与缩进
- 参数占位符
- 调用函数

【如何使用本文件】
1. 运行本文件：uv run python 02_Function_Definition.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- def 行末尾要写冒号
- 函数体必须缩进
- 参数是调用时传入的变量
"""


# ===== Learn 1: the basic function structure =====
def print_welcome():
    # This indented block is the function body.
    print("Welcome!")
    print("This is a function.")


print("Before the call")
print_welcome()
print("After the call")

# ===== Practice 1 =====
# Define print_line() that prints 30 hyphens.
# Call it two times.
# Write your code below ↓

def print_line():
    print("-" * 30)

print_line()
print_line()

# ===== Learn 2: a function with one parameter =====
def greet(name):
    print(f"Hello, {name}!")


greet("Alice")
greet("Bob")

# name is a local parameter: each call receives its own value.

# ===== Practice 2 =====
# Define print_square(size) that prints a square of stars.
# For size = 3, the output should be:
#   ***
#   ***
#   ***
# Call print_square(3).
# Write your code below ↓

def print_square(size:int):
    if size >= 0:
        for i in range(size):
            print("*" * size)
        return True
    else:
        return False

size = int(input("SIZE:"))
if print_square(size):
    print("Print Success")
else:
    print("Print Failed")

# ===== Big Exercise: receipt header =====
# Define print_receipt_header(shop_name) that prints:
#   ====================
#   SHOP_NAME
#   ====================
# Call it with "Python Store" and "Book Store".
# Write your code below ↓

def print_receipt_header(shop_name):
    print("=" * 20)
    print(shop_name)
    print("=" * 20)

print_receipt_header("Python Store")
print_receipt_header("Book Store")


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def print_line():
#       print("-" * 30)
#   print_line()
#   print_line()
# Practice 2:
#   def print_square(size):
#       for _ in range(size):
#           print("*" * size)
#   print_square(3)
# Big Exercise:
#   def print_receipt_header(shop_name):
#       print("=" * 20)
#       print(shop_name)
#       print("=" * 20)
#   print_receipt_header("Python Store")
#   print_receipt_header("Book Store")
