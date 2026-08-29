r'''
==================================================
第 07 课：函数进阶：递归  |  Functions: Recursion
菜单对应：menu.md 第 69 课
==================================================

【本课说明】
函数调用自身解决规模更小的同类问题，并学习递归的终止条件。

【本课内容】
- 递归函数
- base case 基准情形
- recursive case 递归情形
- 调用栈

【如何使用本文件】
1. 运行本文件：uv run python 07_Recursion.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 必须有能触发的终止条件
- 每次递归都要让问题变小
- 递归太深会产生 RecursionError
'''

# ===== Learn 1: countdown recursion =====
def countdown(number):
    if number == 0:                 # base case: stop here
        print("Go!")
        return
    print(number)
    countdown(number - 1)           # recursive case: smaller problem

countdown(3)

# ===== Practice 1 =====
# Define recursive countdown_up(number) that prints 1 through number,
# then prints "Done!". Test it with 4.
# Write your code below ↓


# ===== Learn 2: recursive factorial =====
def factorial(number):
    if number <= 1:                 # 0! and 1! are 1
        return 1
    return number * factorial(number - 1)

print(factorial(5))                 # 120

# factorial(5) waits for factorial(4), which waits for factorial(3), and so on.

# ===== Practice 2 =====
# Define recursive sum_to(number) that returns 1 + 2 + ... + number.
# Print sum_to(5).
# Write your code below ↓


# ===== Learn 3: recursive power =====
def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

print(power(2, 4))                 # 16

# ===== Big Exercise: recursive digit sum =====
# Define digit_sum(number) recursively:
#   digit_sum(0) returns 0.
#   Otherwise return number % 10 + digit_sum(number // 10).
# Print digit_sum(12345), which should be 15.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def countdown_up(number):
#       if number == 0:
#           print("Done!")
#           return
#       countdown_up(number - 1)
#       print(number)
#   countdown_up(4)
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
