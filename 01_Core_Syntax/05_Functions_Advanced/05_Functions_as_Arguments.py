r'''
==================================================
第 05 课：函数进阶：函数作为参数  |  Functions as Arguments
菜单对应：menu.md 第 67 课
==================================================

【本课说明】
理解函数也是对象，可以保存到变量、作为参数传入，甚至作为结果返回。

【本课内容】
- 函数赋值
- 高阶函数
- 回调函数
- sorted 的 key 参数

【如何使用本文件】
1. 运行本文件：uv run python 05_Functions_as_Arguments.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 传入函数时不要立即加括号
- operation(...) 是调用，operation 是函数对象
- 回调函数的输入输出要符合调用方的约定
'''

# ===== Learn 1: pass a function as an argument =====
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
# Define subtract(a, b) and divide(a, b).
# Use apply_operation() to calculate 10 - 3 and 20 / 5.
# Write your code below ↓


# ===== Learn 2: return a function =====
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5))
print(triple(5))

# ===== Practice 2 =====
# Define make_power(exponent) that returns a function.
# The returned function should raise its argument to exponent.
# Create square = make_power(2) and print square(6).
# Write your code below ↓


# ===== Learn 3: named functions as sorting keys =====
def get_score(record):
    return record[1]

students = [("Alice", 92), ("Bob", 76), ("Charlie", 88)]
print(sorted(students, key=get_score))
print(sorted(students, key=get_score, reverse=True))

# ===== Big Exercise: flexible list processor =====
# Define process_numbers(numbers, operation) that returns a new list
# containing operation(number) for every number.
# Define double(number) and square(number), then process [1, 2, 3]
# with both functions and print both results.
# Write your code below ↓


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
