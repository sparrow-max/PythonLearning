r"""
==================================================
第 05 课：函数基础：函数嵌套调用  |  Functions: Nested Calls
菜单对应：menu.md 第 61 课
==================================================

【本课说明】
让一个函数调用另一个函数，把多个小步骤组合成清晰的处理流程。

【本课内容】
- 函数调用函数
- 调用链
- 函数组合
- 分解复杂任务

【如何使用本文件】
1. 运行本文件：uv run python 05_Nested_Function_Calls.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先定义被调用的函数
- 区分‘嵌套调用’与‘嵌套定义’
- 每个函数最好只负责一个明确步骤
"""


# ===== Learn 1: one function calls another =====
def add_one(number):
    return number + 1


def double(number):
    return number * 2


print(double(add_one(4)))  # double(5) -> 10

# The inside call runs first, then its result goes to the outside call.

# ===== Practice 1 =====
# Define square(number) and add_ten(number).
# Use a nested call to square(add_ten(5)) and print the result.
# Write your code below ↓

def add_ten(number):
    '''Add ten to a number.'''
    return number + 10

def square(number):
    '''Square a number.'''
    return number * number

print(square(add_ten(5)))

# ===== Learn 2: build a processing pipeline =====
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def temperature_message(celsius):
    fahrenheit = celsius_to_fahrenheit(celsius)
    return f"{celsius} C = {fahrenheit:.1f} F"


print(temperature_message(25))
print(temperature_message(0))

# ===== Practice 2 =====
# Define:
#   calculate_subtotal(price, quantity) -> price * quantity
#   add_tax(amount) -> amount * 1.1
# Print the final amount by nesting add_tax(calculate_subtotal(...)).
# Write your code below ↓

def calculate_subtotal(price, quantity):
    return price * quantity

def add_tax(amount):
    return amount * 1.1

print(add_tax(calculate_subtotal(20, 3)))

# ===== Learn 3: compose text helpers =====
def clean_name(name):
    return name.strip().title()


def make_email(name):
    clean = clean_name(name)
    return clean.lower().replace(" ", ".") + "@example.com"


print(make_email("  alice smith  "))

# ===== Big Exercise: order summary pipeline =====
# Define three functions:
#   1. clean_product(name): strip and title-case the name.
#   2. calculate_total(price, quantity): return price * quantity.
#   3. make_order_summary(name, price, quantity): call the first two helpers
#      and return a sentence such as "Book x 2 = 40.00".
# Call make_order_summary("  python book ", 20.0, 2) and print it.
# Write your code below ↓

def clean_product(name:str) -> str:
    return name.strip().title()

def calculate_total(price:float,quantity:float) -> float:
    return price * quantity

def make_order_summary(name, price, quantity):
    return f"{clean_product(name)} x {quantity:d} = {calculate_total(price,quantity):.2f}"

print(make_order_summary("  python book ", 20.0, 2))

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def square(number):
#       return number ** 2
#   def add_ten(number):
#       return number + 10
#   print(square(add_ten(5)))
# Practice 2:
#   def calculate_subtotal(price, quantity):
#       return price * quantity
#   def add_tax(amount):
#       return amount * 1.1
#   print(add_tax(calculate_subtotal(20, 3)))
# Big Exercise:
#   def clean_product(name):
#       return name.strip().title()
#   def calculate_total(price, quantity):
#       return price * quantity
#   def make_order_summary(name, price, quantity):
#       product = clean_product(name)
#       total = calculate_total(price, quantity)
#       return f"{product} x {quantity} = {total:.2f}"
#   print(make_order_summary("  python book ", 20.0, 2))
