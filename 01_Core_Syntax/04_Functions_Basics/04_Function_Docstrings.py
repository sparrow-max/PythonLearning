r"""
==================================================
第 04 课：函数基础：函数说明文档  |  Functions: Docstrings
菜单对应：menu.md 第 60 课
==================================================

【本课说明】
用 docstring 说明函数用途、参数和返回值，让代码更容易理解和维护。

【本课内容】
- docstring 位置
- 函数的 __doc__
- 参数和返回值说明
- 文档与实现保持一致

【如何使用本文件】
1. 运行本文件：uv run python 04_Function_Docstrings.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- docstring 必须紧跟在 def 行下面
- 普通注释不会成为 __doc__
- 文档写实际行为，不要写过时内容
"""


# ===== Learn 1: a function docstring =====
def greet(name):
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


print(greet("Alice"))
print(greet.__doc__)

# The string immediately inside the function is its docstring.

# ===== Practice 1 =====
# Define square(number) with a docstring that says what it returns.
# Return number squared, call it with 6, and print the result and __doc__.
# Write your code below ↓

def square(number):
    '''Return a number which is the square of the input number.'''
    return number ** 2

print(square(3))
print(square.__doc__)

# ===== Learn 2: document parameters and return values =====
def rectangle_area(width, height):
    """Calculate the area of a rectangle.

    Parameters:
        width: The rectangle width.
        height: The rectangle height.

    Returns:
        The rectangle area.
    """
    return width * height


print(rectangle_area(5, 4))

# A docstring describes the public behavior; comments explain local details.

# ===== Practice 2 =====
# Define is_valid_score(score) with a docstring.
# It should return True when 0 <= score <= 100.
# Print its result for 85 and 120.
# Write your code below ↓

def is_valid_score(score):
    "Judge whether a score is valid (between 0 and 100)."
    return 0 <= score <= 100

print(is_valid_score(85), is_valid_score(120), sep="\n")

print(is_valid_score.__doc__)

# ===== Big Exercise: documented converter =====
# Define celsius_to_fahrenheit(celsius) with a useful docstring.
# Formula: fahrenheit = celsius * 9 / 5 + 32.
# Call it with 0 and 100, and print both results.
# Write your code below ↓

def celsius_to_fahrenheit(celsius):
    "Convert a Celsius temperature to Fahrenheit."
    return celsius * 9 / 5 + 32

print(celsius_to_fahrenheit(0), celsius_to_fahrenheit(100), sep="\n")
print(celsius_to_fahrenheit.__doc__)

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def square(number):
#       '''Return the square of number.'''
#       return number ** 2
#   print(square(6))
#   print(square.__doc__)
# Practice 2:
#   def is_valid_score(score):
#       '''Return True when score is between 0 and 100.'''
#       return 0 <= score <= 100
#   print(is_valid_score(85))
#   print(is_valid_score(120))
# Big Exercise:
#   def celsius_to_fahrenheit(celsius):
#       '''Convert a Celsius temperature to Fahrenheit.'''
#       return celsius * 9 / 5 + 32
#   print(celsius_to_fahrenheit(0))
#   print(celsius_to_fahrenheit(100))
