r'''
==================================================
第 21 课：数据容器总结  |  Data Containers: Summary
菜单对应：menu.md 第 56 课
==================================================

【本课说明】
比较四种容器，练习嵌套结构和容器类型选择。

【本课内容】
- 四种容器对比
- 容器转换
- 嵌套容器
- 综合案例

【如何使用本文件】
1. 运行本文件：uv run python 21_Containers_Summary.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先根据需求选择容器
- 转换可能改变顺序或去重
- 复杂结构先画出数据形状
'''

# ===== Learn 1: choose a container =====
# Ordered and changeable -> list
shopping = ["milk", "bread"]

# Ordered and fixed -> tuple
rgb = (255, 128, 0)

# Unique membership values -> set
tags = {"python", "data"}

# Named fields -> dict
user = {"name": "Alice", "age": 20}

print(shopping, rgb, sorted(tags), user)

# ===== Practice 1 =====
# For each requirement, write the best container type in a comment,
# then create an example:
#   1. A fixed GPS coordinate
#   2. A changing queue of tasks
#   3. Unique permissions
#   4. Product information with named fields
# Write your code below ↓

gps = (40.7128, -74.0060)

tasks = ["play", "study", "work"]

permission = {"read", "write"}

product = {"name": "Pen", "price": 2.5}

# ===== Learn 2: useful conversions =====
numbers_list = [1, 2, 2, 3]
numbers_tuple = tuple(numbers_list)
numbers_set = set(numbers_list)
back_to_list = list(numbers_set)

print(numbers_tuple)
print(sorted(numbers_set))
print(sorted(back_to_list))

# ===== Practice 2 =====
# Given words = ["python", "sql", "python", "ai"]:
# create a tuple, a set, and a sorted list of unique words.
# Write your code below ↓

words = ["python", "sql", "python", "ai"]


words_tuple = tuple(words)

unique_words = sorted(set(words))

unique_words_list = list(unique_words)

print(unique_words)

# ===== Learn 3: nested containers =====
orders = [
    {"id": "A001", "items": ["Pen", "Book"], "paid": True},
    {"id": "A002", "items": ["Bag"], "paid": False},
]
for order in orders:
    print(order["id"], order["items"], order["paid"])

# ===== Big Exercise: mini contact book =====
# Build a contact book as a dictionary:
#   key = contact name
#   value = a dictionary containing phone and tags (a set)
# Add at least three contacts.
# Then:
#   1. Print every contact.
#   2. Add a tag to one contact.
#   3. Find and print contacts with the tag "work".
#   4. Assert that a chosen contact exists.
# Write your code below ↓
contacts = {
    "Alice": {"phone": "1001", "tags": {"work", "python"}},
    "Bob": {"phone": "1002", "tags": {"family"}},
    "Charlie": {"phone": "1003", "tags": {"work"}},
}
for name, info in contacts.items():
    print(name, info)

contacts["Bob"]["tags"].add("work")

for name, info in contacts.items():
    if "work" in info["tags"]:
        print(name, info)

assert "Alice" in contacts

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   coordinate = (39.9, 116.4)          # tuple: fixed
#   tasks = ["read", "practice"]       # list: changes
#   permissions = {"read", "write"}    # set: unique
#   product = {"name": "Pen", "price": 2.5}  # dict: named fields
# Practice 2:
#   words = ["python", "sql", "python", "ai"]
#   print(tuple(words))
#   print(set(words))
#   print(sorted(set(words)))
# Big Exercise:
#   contacts = {
#       "Alice": {"phone": "1001", "tags": {"work", "python"}},
#       "Bob": {"phone": "1002", "tags": {"family"}},
#       "Charlie": {"phone": "1003", "tags": {"work"}},
#   }
#   contacts["Bob"]["tags"].add("work")
#   for name, info in contacts.items():
#       print(name, info)
#   for name, info in contacts.items():
#       if "work" in info["tags"]:
#           print(name)
#   assert "Alice" in contacts
