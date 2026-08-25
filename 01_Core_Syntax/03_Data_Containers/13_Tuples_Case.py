r'''
==================================================
第 13 课：元组案例  |  Tuples: Case Study
菜单对应：menu.md 第 48 课
==================================================

【本课说明】
用元组保存坐标、记录和不可变配置。

【本课内容】
- 坐标处理
- 元组记录
- 遍历元组列表
- count 与 index

【如何使用本文件】
1. 运行本文件：uv run python 13_Tuples_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 适合固定结构，不适合频繁修改
- 元组中的列表仍然可以修改
- 不要为了省括号而牺牲可读性
'''

# ===== Learn 1: coordinates =====
origin = (0, 0)
point = (3, 4)
dx = point[0] - origin[0]
dy = point[1] - origin[1]
print(f"Move by ({dx}, {dy})")

# ===== Practice 1 =====
# Given start = (2, 3) and end = (8, 10),
# calculate and print the horizontal and vertical movement.
# Write your code below ↓

start = (2, 3)

end = (8, 10)

horizontal = end[0] - start[0]

vertical = end[1] - start[1]

print(f"Move by ({horizontal}, {vertical})")

# ===== Learn 2: records in a list =====
students = [
    ("Alice", 92),
    ("Bob", 76),
    ("Charlie", 88),
]
for name, score in students:
    print(f"{name}: {score}")

# ===== Practice 2 =====
# Given products = [("Pen", 2.0), ("Book", 15.5), ("Bag", 49.9)],
# print each product name and price using tuple unpacking in the loop.
# Write your code below ↓

products = [("Pen", 2.0), ("Book", 15.5), ("Bag", 49.9)]

for product in products:
    name, price = product
    print(f"{name}: {price:.1f}")

# ===== Learn 3: tuple methods =====
values = (1, 2, 2, 3, 2)
print(values.count(2))
print(values.index(3))
print(4 in values)

# ===== Big Exercise: grade records =====
# Given records = [("Alice", 90, 95), ("Bob", 72, 80), ("Charlie", 88, 84)]:
#   1. Unpack each record in a loop.
#   2. Calculate each student's average.
#   3. Print the name, average, and whether the student passes (average >= 60).
# Write your code below ↓

records = [("Alice", 90, 95), ("Bob", 72, 80), ("Charlie", 88, 84)]

for record in records:
    name, score1, score2 = record
    average = (score1 + score2) / 2
    status = "Pass" if average >= 60 else "Fail"
    print(f"{name}: {average:.1f} - {status}")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   start = (2, 3)
#   end = (8, 10)
#   print(end[0] - start[0], end[1] - start[1])
# Practice 2:
#   products = [("Pen", 2.0), ("Book", 15.5), ("Bag", 49.9)]
#   for name, price in products:
#       print(f"{name}: {price:.1f}")
# Big Exercise:
#   records = [("Alice", 90, 95), ("Bob", 72, 80), ("Charlie", 88, 84)]
#   for name, score1, score2 in records:
#       average = (score1 + score2) / 2
#       status = "Pass" if average >= 60 else "Fail"
#       print(f"{name}: {average:.1f} - {status}")
