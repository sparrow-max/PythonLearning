r'''
==================================================
第 12 课：元组 tuple：组包与解包  |  Tuples: Packing and Unpacking
菜单对应：menu.md 第 47 课
==================================================

【本课说明】
学习多个值如何自动组包，以及如何解包到多个变量。

【本课内容】
- 组包
- 普通解包
- 星号解包
- 变量交换

【如何使用本文件】
1. 运行本文件：uv run python 12_Tuples_Packing_Unpacking.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 解包的变量数量要匹配
- 星号变量接收的是列表
- 解包不是复制，元素仍可能是可变对象
'''

# ===== Learn 1: packing =====
# Several comma-separated values are packed into a tuple.
book = "Python", 39.9, "beginner"
print(book, type(book))

# ===== Practice 1 =====
# Pack the values "Alice", 20, and "Beijing" into one tuple.
# Print the tuple and its type.
# Write your code below ↓

tuple = "Alice", 20, "Beijing"

print(tuple, type(tuple))

# ===== Learn 2: unpacking =====
book = ("Python", 39.9, "beginner")
title, price, level = book
print(title, price, level)

# Nested unpacking
student = ("Alice", (90, 95))
name, (math_score, english_score) = student
print(name, math_score, english_score)

# ===== Practice 2 =====
# Unpack point = (10, 20, 30) into x, y, z.
# Then unpack record = ("Bob", (80, 88)) into name, score pair variables.
# Write your code below ↓
point = (10, 20, 30)

x, y, z =point

record = ("Bob", (80, 88))

name, score_pair = record
math_score, english_score = score_pair

print(x, y, z, name, math_score, english_score)


# ===== Learn 3: starred unpacking and swapping =====
values = (1, 2, 3, 4, 5)
first, *middle, last = values
print(first, middle, last)

left = "left"
right = "right"
left, right = right, left
print(left, right)

# ===== Big Exercise: measurement record =====
# Given measurement = ("room-A", 12.5, 8.0, 3.2):
#   1. Unpack room, length, width, height.
#   2. Calculate floor area and volume.
#   3. Print a readable report.
# Write your code below ↓

measurement = ("room-A", 12.5, 8.0, 3.2)

room, length, width, height = measurement
area = length * width
volume = area * height
print(f"{room}: area={area:.1f}, volume={volume:.1f}")


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   person = "Alice", 20, "Beijing"
#   print(person, type(person))
# Practice 2:
#   point = (10, 20, 30)
#   x, y, z = point
#   record = ("Bob", (80, 88))
#   name, (score1, score2) = record
#   print(x, y, z, name, score1, score2)
# Big Exercise:
#   measurement = ("room-A", 12.5, 8.0, 3.2)
#   room, length, width, height = measurement
#   area = length * width
#   volume = area * height
#   print(f"{room}: area={area:.1f}, volume={volume:.1f}")
