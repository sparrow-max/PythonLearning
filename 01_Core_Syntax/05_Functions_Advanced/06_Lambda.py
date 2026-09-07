r"""
==================================================
第 06 课：函数进阶：匿名函数  |  Functions: Lambda Expressions
菜单对应：menu.md 第 68 课
==================================================

【本课说明】
lambda 是一种匿名函数表达式，适合在只需要一次、逻辑很短的地方快速提供一个函数。

语法是 `lambda 参数: 表达式`。表达式的结果会自动成为返回值，不需要写 return。

【本课内容】
- lambda 的语法和自动返回
- lambda 作为高阶函数的参数
- sorted() 的 key
- map() 转换与 filter() 过滤
- lambda 与 def 的取舍

【如何使用本文件】
1. 运行本文件：uv run python 06_Lambda.py
2. 先把每个 lambda 改写成 def，再对照两种写法
3. 对 sorted、map、filter，明确它们何时调用 lambda、传入什么值
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- lambda 只能包含一个表达式，不能直接写多条语句
- lambda 不需要也不能写普通的 return 语句
- 复杂逻辑、需要复用或需要文档时应使用 def
- map 和 filter 返回可迭代对象，常用 list() 查看或保存结果
- sorted 的 key 函数接收一个元素，并返回用于比较的值
"""


# ===== Learn 1: lambda basics =====
# lambda parameters: expression
# The expression is evaluated when the receiving function calls the lambda.
def run_binary(operation, left, right):
    return operation(left, right)


print(run_binary(lambda a, b: a + b, 3, 5))


# This is equivalent to a small def function:
def add_with_def(a, b):
    return a + b


print(add_with_def(3, 5))

# ===== Practice 1 =====
# Define check_number(number, predicate) that returns predicate(number).
# Then pass an inline lambda predicate for the even-number test:
# check_number(8, lambda number: number % 2 == 0)
# Print the results for 8 and 7.
# Write your code below ↓

def check_number(number, predicate):
    return predicate(number)

print(check_number(8, lambda number: number % 2 == 0))
print(check_number(7, lambda number: number % 2 == 0))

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

words = ["python", "is", "powerful", "and", "clear"]

sorted_words = sorted(words, key = lambda word: len(word))

print(sorted_words)

# ===== Learn 3: map and filter =====
numbers = [1, 2, 3, 4, 5]
# A comprehension is clearest when the goal is a new list.
squares = [number**2 for number in numbers]
# A generator expression is clear when sum() only needs one value at a time.
square_total = sum(number**2 for number in numbers)
# The equivalent map form would be:
# square_total = sum(map(lambda number: number ** 2, numbers))
evens = list(filter(lambda number: number % 2 == 0, numbers))
print(squares)
print(square_total)
print(evens)

# ===== Big Exercise: score processing =====
# Given scores = [55, 72, 88, 59, 96]:
#   1. Use filter + lambda to keep scores >= 60.
#   2. Use a list comprehension to add 5 bonus points to every score.
#      A comprehension is clearer when a list is the desired result.
#   3. Use sorted + lambda to sort the original scores from high to low.
# Print all three results.
# Write your code below ↓

scores = [55, 72, 88, 59, 96]

scores_above_60 = [*filter(lambda score: score >= 60, scores)]

print(scores_above_60)

scores_above_60_bonus = [score + 5 for score in scores_above_60]

print(scores_above_60_bonus)

sorted_scores = sorted(scores, key=lambda score: score, reverse=True)

print(sorted_scores)

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def check_number(number, predicate):
#       return predicate(number)
#   print(check_number(8, lambda number: number % 2 == 0))
#   print(check_number(7, lambda number: number % 2 == 0))
# Practice 2:
#   words = ["python", "is", "powerful", "and", "clear"]
#   print(sorted(words, key=lambda word: len(word)))
# Big Exercise:
#   scores = [55, 72, 88, 59, 96]
#   passed = list(filter(lambda score: score >= 60, scores))
#   bonus = [score + 5 for score in scores]
#   ordered = sorted(scores, key=lambda score: score, reverse=True)
#   print(passed)
#   print(bonus)
#   print(ordered)
