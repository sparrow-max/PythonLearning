r'''
==================================================
第 14 课：元组案例：优化  |  Tuples: Optimized Case
菜单对应：menu.md 第 49 课
==================================================

【本课说明】
使用固定结构的元组减少重复变量，并让遍历代码更清晰。

【本课内容】
- 平行列表的问题
- 元组记录替代平行列表
- 解包让代码更易读

【如何使用本文件】
1. 运行本文件：uv run python 14_Tuples_Case_Optimized.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 元组不是为了盲目追求性能
- 数据结构清晰通常比微小优化更重要
- 固定结构用元组，变化结构用列表
'''

# ===== Learn 1: the parallel-list problem =====
names = ["Alice", "Bob", "Charlie"]
scores = [92, 76, 88]
for index in range(len(names)):
    print(names[index], scores[index])

# A list of tuples keeps each record together.
records = [("Alice", 92), ("Bob", 76), ("Charlie", 88)]
for name, score in records:
    print(name, score)

# ===== Practice 1 =====
# Convert these parallel lists into a list of tuples:
#   cities = ["Beijing", "Shanghai", "Shenzhen"]
#   populations = [21.5, 24.8, 17.6]
# Print each city and its population using tuple unpacking.
# Write your code below ↓

cities = ["Beijing", "Shanghai", "Shenzhen"]

populations = [21.5, 24.8, 17.6]

records = []

for index in range(len(cities)):
    records.append((cities[index],populations[index]))

for city, population in records:
    print(f"{city}: {population}")

# ===== Learn 2: fixed versus changing data =====
# A coordinate has a fixed shape: use a tuple.
location = (39.9, 116.4)

# A task list changes as tasks are added or removed: use a list.
tasks = ["read", "practice"]
tasks.append("review")
print(location)
print(tasks)

# ===== Practice 2 =====
# Represent three products as tuples of (name, price).
# Store them in a list, then print the most expensive price using max().
# Write your code below ↓

products = [("product1", 11.9), ("product2", 22.9), ("product3", 33.9)]

print(max(products))

# ===== Learn 3: tuple records can contain mutable values =====
record = ("Alice", ["Python", "SQL"])
record[1].append("AI")       # the tuple shape is fixed, but the inner list changes
print(record)

# ===== Big Exercise: optimized contact records =====
# Start with separate lists of names and emails, then reorganize the data
# into records = [(name, email), ...].
# Print each contact in the format "name <email>".
# Add one new contact without creating another parallel list.
# Write your code below ↓

names = ["Alice", "Bob"]
emails = ["alice@example.com", "bob@example.com"]
records = []

for index in range(len(names)):
    records.append((names[index], emails[index]))

for name, email in records:
    print(f"{name} <{email}>")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   cities = ["Beijing", "Shanghai", "Shenzhen"]
#   populations = [21.5, 24.8, 17.6]
#   records = []
#   for index in range(len(cities)):
#       records.append((cities[index], populations[index]))
#   for city, population in records:
#       print(city, population)
# Practice 2:
#   products = [("Pen", 2.0), ("Book", 15.5), ("Bag", 49.9)]
#   print(max(price for name, price in products))
# Big Exercise:
#   names = ["Alice", "Bob"]
#   emails = ["alice@example.com", "bob@example.com"]
#   records = []
#   for index in range(len(names)):
#       records.append((names[index], emails[index]))
#   records.append(("Charlie", "charlie@example.com"))
#   for name, email in records:
#       print(f"{name} <{email}>")
