r'''
==================================================
第 07 课：列表案例三：列表推导式  |  Lists: Comprehensions
菜单对应：menu.md 第 42 课
==================================================

【本课说明】
用一行表达式从已有可迭代对象创建新列表。

【本课内容】
- 基本列表推导式
- 带 if 的过滤
- if...else 表达式
- 可读性与普通 for 的取舍

【如何使用本文件】
1. 运行本文件：uv run python 07_Lists_Comprehension.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 结果写在左侧表达式
- 过滤条件写在 for 后面的 if
- 复杂逻辑不要强行压缩成一行
'''

# ===== Learn 1: basic list comprehension =====
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]
print(squares)

# The same operation with a normal loop:
squares_loop = []
for number in numbers:
    squares_loop.append(number ** 2)
print(squares_loop)

# ===== Practice 1 =====
# Use a list comprehension to create:
#   1. cubes of numbers 1 through 5
#   2. uppercase versions of ["python", "sql", "ai"]
# Write your code below ↓

nums = [number ** 3  for number in range(1,6)]

print(nums)

upppercase = [word.upper() for word in ["python", "sql", "ai"]]
print(upppercase)


# ===== Learn 2: filtering with if =====
even_numbers = [number for number in range(1, 11) if number % 2 == 0]
long_words = [word for word in ["cat", "python", "container", "ai"] if len(word) >= 4]
print(even_numbers)
print(long_words)

# ===== Practice 2 =====
# Given scores = [45, 72, 88, 59, 96], create:
#   1. a list containing only scores >= 60
#   2. a list containing the failed scores (< 60)
# Write your code below ↓

scores = [45, 72, 88, 59, 96]

pass_scores = [s for s in scores if s >= 60]
fail_scores = [s for s in scores if s < 60]

print(pass_scores)
print(fail_scores)

# ===== Learn 3: conditional expression in a comprehension =====
labels = ["Pass" if score >= 60 else "Fail" for score in [55, 60, 82]]
print(labels)

# ===== Big Exercise: data cleaning =====
# Given raw_names = [" alice ", "BOB", " Charlie", "bob "]:
#   1. Strip whitespace and capitalize each name with a comprehension.
#   2. Create a second list containing only names with at least 4 letters.
#   3. Print both lists.
# Write your code below ↓

raw_names = [" alice ", "BOB", " Charlie", "bob "]

Strip_names = [name.strip() for name in raw_names]
Capital_names = [name.capitalize() for name in Strip_names]
Long_names = [name for name in Capital_names if len(name) >= 4]

print(Capital_names)
print(Long_names)


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   cubes = [number ** 3 for number in range(1, 6)]
#   words = ["python", "sql", "ai"]
#   upper_words = [word.upper() for word in words]
#   print(cubes)
#   print(upper_words)
# Practice 2:
#   scores = [45, 72, 88, 59, 96]
#   passed = [score for score in scores if score >= 60]
#   failed = [score for score in scores if score < 60]
#   print(passed)
#   print(failed)
# Big Exercise:
#   raw_names = [" alice ", "BOB", " Charlie", "bob "]
#   names = [name.strip().capitalize() for name in raw_names]
#   long_names = [name for name in names if len(name) >= 4]
#   print(names)
#   print(long_names)
