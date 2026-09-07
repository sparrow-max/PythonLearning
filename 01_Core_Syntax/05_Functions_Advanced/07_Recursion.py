r"""
==================================================
第 07 课：函数进阶：递归  |  Functions: Recursion
菜单对应：menu.md 第 69 课
==================================================

【本课说明】
递归是函数调用自身。它适合描述“一个大问题可以拆成同样形式的小问题”的结构，例如树、嵌套列表和分治问题。

一个正确的递归函数必须同时包含：
1. Base case（基准情形）：问题已经足够小，直接返回，不再递归。
2. Recursive case（递归情形）：把问题变小，并调用自己处理剩余部分。

调用自身时，Python 会把每一层调用暂存在调用栈中；最深层返回后，结果才会逐层返回。

【本课内容】
- 递归函数的两个组成部分
- 调用栈和执行顺序
- 递归与循环的关系
- 阶乘、幂和数字处理
- 如何避免无限递归

【如何使用本文件】
1. 运行本文件：uv run python 07_Recursion.py
2. 先用纸笔写出前几层调用，再运行示例观察返回顺序
3. 对每个递归函数回答：什么时候停止？每次调用如何变小？
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 没有能触发的 base case 会无限调用，最终产生 RecursionError
- 每次递归必须让参数更接近 base case
- 递归深度有限；简单计数问题通常用循环更节省调用栈
- 负数、空列表等边界输入也要提前设计行为
"""


# ===== Learn 1: countdown recursion =====
# Trace countdown(3): 3 -> 2 -> 1 -> 0. The call at 0 reaches the
# base case and returns; then the waiting calls finish one by one.
def countdown(number):
    if number == 0:  # base case: stop here
        print("Go!")
        return
    print(number)
    countdown(number - 1)  # recursive case: smaller problem


countdown(3)

# ===== Practice 1 =====
# Preserve the initial value in original_number during every recursive call.
# The base case returns silently. While calls return, print number; after
# printing, use `number == original_number` to print "Done!" only once.
# Define recursive countdown_up(number, original_number) that prints 1 through
# number and then prints "Done!". Test it with countdown_up(4, 4).
# Write your code below ↓


def countdown_up(number, original_number):
    if number == 0:
        return
    countdown_up(number - 1, original_number)
    print(number)
    if number == original_number:
        print("Done!")


countdown_up(4, 4)


# ===== Learn 2: recursive factorial =====
def factorial(number):
    if number <= 1:  # 0! and 1! are 1
        return 1
    return number * factorial(number - 1)


print(factorial(5))  # 120

# The mathematical rule is factorial(n) = n * factorial(n - 1).
# Therefore factorial(5) becomes 5 * factorial(4), then 4 * factorial(3),
# until factorial(1) returns 1. The multiplication happens while calls return.
# factorial(5) waits for factorial(4), which waits for factorial(3), and so on.

# ===== Practice 2 =====
# Use the equation sum_to(n) = n + sum_to(n - 1).
# Choose a base result for 0, then make the argument smaller on every call.
# Define recursive sum_to(number) that returns 1 + 2 + ... + number.
# Print sum_to(5).
# Write your code below ↓


def sum_to(number):
    if number == 0:
        return 0
    return number + sum_to(number - 1)


print(sum_to(5))  # 15


# ===== Learn 3: recursive power =====
# Each call reduces exponent by one. When exponent reaches zero,
# the base case returns 1, so the pending multiplications can finish.
def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


print(power(2, 4))  # 16

# ===== Big Exercise: recursive digit sum =====
# Suggested trace for 12345:
#   5 + digit_sum(1234)
#   5 + 4 + digit_sum(123)
#   ...
#   5 + 4 + 3 + 2 + 1 + digit_sum(0)
#   The base case returns 0 and the waiting additions finish.
# Define digit_sum(number) recursively:
#   digit_sum(0) returns 0.
#   Otherwise return number % 10 + digit_sum(number // 10).
# Print digit_sum(12345), which should be 15.
# Write your code below ↓


def digit_sum(number):
    if number == 0:
        return 0
    return number % 10 + digit_sum(number // 10)


print(digit_sum(12345))  # 15

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def countdown_up(number, original_number):
#       if number == 0:
#           return
#       countdown_up(number - 1, original_number)
#       print(number)
#       if number == original_number:
#           print("Done!")
#   countdown_up(4, 4)
# Practice 2:
#   def sum_to(number):
#       if number <= 0:
#           return 0
#       return number + sum_to(number - 1)
#   print(sum_to(5))
# Big Exercise:
#   def digit_sum(number):
#       if number == 0:
#           return 0
#       return number % 10 + digit_sum(number // 10)
#   print(digit_sum(12345))
