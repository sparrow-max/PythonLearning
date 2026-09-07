r"""
==================================================
第 05 课：函数进阶：函数作为参数  |  Functions as Arguments
菜单对应：menu.md 第 67 课
==================================================

【本课说明】
在 Python 中，函数也是对象。除了“调用函数”，还可以把函数保存到变量、作为参数传给另一个函数，或者作为返回值交给调用者。

接收函数或返回函数的函数叫高阶函数；被传入、稍后由高阶函数调用的函数常叫回调函数。

【本课内容】
- 函数对象与函数调用的区别
- 函数赋值
- 高阶函数与回调函数
- 函数作为返回值与闭包
- sorted() 的 key 参数

【如何使用本文件】
1. 运行本文件：uv run python 05_Functions_as_Arguments.py
2. 先区分“传入函数本身”和“传入函数调用结果”，再运行示例
3. 跟踪每个回调函数收到什么参数、返回什么结果
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- `operation` 是函数对象，`operation(...)` 才是调用
- 传入回调时写 `add`，不要写 `add()`
- 回调函数的参数数量和返回值必须符合调用方约定
- 闭包会记住外层变量，但每次工厂函数调用可以产生独立状态
"""


# ===== Learn 1: pass a function as an argument =====
# A function name without parentheses refers to the function object.
# Parentheses call the function immediately and produce its return value.


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def apply_operation(a, b, operation):
    return operation(a, b)


print(apply_operation(3, 4, add))
print(apply_operation(3, 4, multiply))

# Pass add, not add(). The receiving function decides when to call it.

# ===== Practice 1 =====
# Both callback functions must accept two arguments and return one result.
# Pass the function names to apply_operation; do not call them first.
# Define subtract(a, b) and divide(a, b).
# Use apply_operation() to calculate 10 - 3 and 20 / 5.
# Write your code below ↓

# def apply_operation(a, b, operation):
#     return operation(a, b)


def subtract(a, b):
    return a - b


def divide(a, b):
    return a / b


print(apply_operation(10, 3, subtract))
print(apply_operation(20, 5, divide))


# ===== Learn 2: return a function =====
# make_multiplier is a function factory: each call creates a new function.
# The returned function remembers the factor from its enclosing scope.
def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5))
print(triple(5))

# ===== Practice 2 =====
# The outer function receives the setting; the inner function receives the data.
# Define make_power(exponent) that returns a function.
# The returned function should raise its argument to exponent.
# Create square = make_power(2) and print square(6).
# Write your code below ↓


def make_power(exponent):
    def power(number):
        return number**exponent

    return power


square = make_power(2)
print(square(6))


# ===== Learn 3: named functions as sorting keys =====
# sorted() calls get_score(record) for each record and compares the
# returned key values. The records themselves stay unchanged.
def get_score(record):
    return record[1]


students = [("Alice", 92), ("Bob", 76), ("Charlie", 88)]
print(sorted(students, key=get_score))
print(sorted(students, key=get_score, reverse=True))

# ===== Big Exercise: flexible list processor =====
# Suggested plan:
#   1. process_numbers creates an empty result list.
#   2. For each number, call operation(number) and append the result.
#   3. Define two callbacks with the same one-argument interface.
#   4. Pass the callbacks without parentheses and compare the two lists.
# Define process_numbers(numbers, operation) that returns a new list
# containing operation(number) for every number.
# Define double(number) and square(number), then process [1, 2, 3]
# with both functions and print both results.
# Write your code below ↓


def process_numbers(numbers, operation):
    result = []
    for number in numbers:
        result.append(operation(number))
    return result


def double(number):
    return number * 2


def square(number):
    return number**2


numbers = [1, 2, 3]
result = process_numbers(numbers, double)
print(result)
result = process_numbers(numbers, square)
print(result)


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def subtract(a, b):
#       return a - b
#   def divide(a, b):
#       return a / b
#   print(apply_operation(10, 3, subtract))
#   print(apply_operation(20, 5, divide))
# Practice 2:
#   def make_power(exponent):
#       def power(number):
#           return number ** exponent
#       return power
#   square = make_power(2)
#   print(square(6))
# Big Exercise:
#   def process_numbers(numbers, operation):
#       result = []
#       for number in numbers:
#           result.append(operation(number))
#       return result
#   def double(number):
#       return number * 2
#   def square(number):
#       return number ** 2
#   print(process_numbers([1, 2, 3], double))
#   print(process_numbers([1, 2, 3], square))
