r"""
==================================================
第 03 课：函数基础：参数与返回值  |  Functions: Parameters and Return Values
菜单对应：menu.md 第 59 课
==================================================

【本课说明】
学习向函数传值，以及用 return 把计算结果交给调用者。

【本课内容】
- 位置参数
- 关键字参数
- return 返回值
- 多个返回值
- None

【如何使用本文件】
1. 运行本文件：uv run python 03_Function_Parameters_Returns.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- return 会立刻结束当前函数
- print 只是显示，return 才能把值交出去
- 没有 return 的函数默认返回 None
"""


# ===== Learn 1: parameters and arguments =====
def introduce(name, city):
    print(f"My name is {name}. I live in {city}.")


introduce("Alice", "Beijing")  # positional arguments
introduce(city="Shanghai", name="Bob")  # keyword arguments

# ===== Practice 1 =====
# Define rectangle_area(width, height) that prints the area.
# Call it once positionally and once with keyword arguments.
# Write your code below ↓


def rectangle_area(width, height):
    print(f"Area: {width * height}")


rectangle_area(1, 2)
rectangle_area(width=3, height=4)


# ===== Learn 2: return a value =====
def add(a, b):
    return a + b


result = add(3, 5)
print(result)
print(add(10, 20) * 2)  # a returned value can be used in another expression


# Compare return with print:
def show_add(a, b):
    print(a + b)


value = show_add(3, 5)
print(value)  # None

# ===== Practice 2 =====
# Define is_even(number) that returns True when number is even,
# otherwise returns False. Print the results for 8 and 7.
# Write your code below ↓


def is_even(number):
    return number % 2 == 0


print(is_even(8))  # True
print(is_even(7))  # False


# ===== Learn 3: multiple return values =====
def divide_with_remainder(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder


q, r = divide_with_remainder(17, 5)
print(q, r)  # 3 2

# ===== Big Exercise: price calculator =====
# Define calculate_total(price, quantity, discount_rate):
#   1. Calculate subtotal = price * quantity.
#   2. Calculate discount = subtotal * discount_rate.
#   3. Return subtotal - discount.
# Call it with 25.0, 4, and 0.1, then print the result to two decimals.
# Write your code below ↓

def calculate_total(price, quantity, discount_rate):
    subtotal = price * quantity
    discount = subtotal * discount_rate
    return subtotal - discount

print(f"Total is {calculate_total(25.0, 4, 0.1):.2f}")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def rectangle_area(width, height):
#       print(width * height)
#   rectangle_area(5, 3)
#   rectangle_area(height=4, width=2)
# Practice 2:
#   def is_even(number):
#       return number % 2 == 0
#   print(is_even(8))
#   print(is_even(7))
# Big Exercise:
#   def calculate_total(price, quantity, discount_rate):
#       subtotal = price * quantity
#       discount = subtotal * discount_rate
#       return subtotal - discount
#   total = calculate_total(25.0, 4, 0.1)
#   print(f"{total:.2f}")
