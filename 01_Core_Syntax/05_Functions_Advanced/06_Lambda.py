r'''
==================================================
第 06 课：函数进阶：匿名函数  |  Functions: Lambda Expressions
菜单对应：menu.md 第 68 课
==================================================

【本课说明】
学习用 lambda 快速创建只有一个表达式的小函数。

【本课内容】
- lambda 语法
- lambda 作为参数
- sorted、map、filter
- lambda 与 def 的取舍

【如何使用本文件】
1. 运行本文件：uv run python 06_Lambda.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- lambda 只能写一个表达式
- 复杂逻辑应使用 def
- map 和 filter 返回可迭代对象，常用 list() 查看结果
'''

# ===== Learn 1: lambda basics =====
# lambda parameters: expression
add = lambda a, b: a + b
print(add(3, 5))

# This is equivalent to a small def function:
def add_with_def(a, b):
    return a + b

print(add_with_def(3, 5))

# ===== Practice 1 =====
# Create a lambda named is_even that returns whether a number is even.
# Print is_even(8) and is_even(7).
# Write your code below ↓


# ===== Learn 2: lambda as a key function =====
students = [
    {"name": "Alice", "score": 92},
    {"name": "Bob", "score": 76},
    {"name": "Charlie", "score": 88},
]
by_score = sorted(students, key=lambda student: student["score"], reverse=True)
print(by_score)

by_name_length = sorted(students, key=lambda student: len(student["name"]))
print(by_name_length)

# ===== Practice 2 =====
# Given words = ["python", "is", "powerful", "and", "clear"],
# use sorted() with a lambda to sort by word length.
# Write your code below ↓


# ===== Learn 3: map and filter =====
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda number: number ** 2, numbers))
evens = list(filter(lambda number: number % 2 == 0, numbers))
print(squares)
print(evens)

# ===== Big Exercise: score processing =====
# Given scores = [55, 72, 88, 59, 96]:
#   1. Use filter + lambda to keep scores >= 60.
#   2. Use map + lambda to add 5 bonus points to every score.
#   3. Use sorted + lambda to sort the original scores from high to low.
# Print all three results.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   is_even = lambda number: number % 2 == 0
#   print(is_even(8))
#   print(is_even(7))
# Practice 2:
#   words = ["python", "is", "powerful", "and", "clear"]
#   print(sorted(words, key=lambda word: len(word)))
# Big Exercise:
#   scores = [55, 72, 88, 59, 96]
#   passed = list(filter(lambda score: score >= 60, scores))
#   bonus = list(map(lambda score: score + 5, scores))
#   ordered = sorted(scores, key=lambda score: score, reverse=True)
#   print(passed)
#   print(bonus)
#   print(ordered)
