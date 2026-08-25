r'''
==================================================
第 17 课：字典 dict：介绍  |  Dictionaries: Basics
菜单对应：menu.md 第 52 课
==================================================

【本课说明】
字典通过 key 保存和查找 value，适合表示带名称的属性。

【本课内容】
- 创建键值对
- 读取和修改 value
- keys、values、items
- 键的唯一性

【如何使用本文件】
1. 运行本文件：uv run python 17_Dictionaries_Basics.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 访问不存在的 key 会产生 KeyError
- 字典 key 必须唯一且可哈希
- in 默认检查 key，不检查 value
'''

# ===== Learn 1: create and access a dictionary =====
student = {"name": "Alice", "age": 20, "score": 92}
print(student["name"])
print(student["score"])
print("age" in student)
print("Alice" in student)       # False: in checks keys

# ===== Practice 1 =====
# Create a book dictionary with title, author, and price.
# Print the title and price, then print whether the key "author" exists.
# Write your code below ↓

book = {"title": "Faust", "author": "Goethe", "price": 20}

print(book["title"], book["price"])
print("author" in book)

# ===== Learn 2: update and inspect =====
student = {"name": "Alice", "age": 20}
student["age"] = 21             # change an existing value
student["city"] = "Beijing"     # add a new key
print(student)
print(student.keys())
print(student.values())
print(student.items())

# ===== Practice 2 =====
# Given product = {"name": "Pen", "price": 2.5},
# change the price to 3.0, add stock = 100, and print the dictionary.
# Write your code below ↓

product = {"name": "pen", "price": 2.5}

product["price"] = 3.0

product["stock"] = 100

# ===== Big Exercise: user profile =====
# Create a profile dictionary with name, age, email, and is_member.
#   1. Print the name and email.
#   2. Change the membership status.
#   3. Add a city.
#   4. Print all key-value pairs with a loop.
# Write your code below ↓

profile = {
    "name": "Alice",
    "age": 20,
    "email": "alice@example.com",
    "is_member": False,
}

print(profile["name"], profile["email"])
profile["is_member"] = True
profile["city"] = "Beijing"
for key, value in profile.items():
    print(f"{key}: {value}")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   book = {"title": "Python Basics", "author": "Alex", "price": 39.9}
#   print(book["title"], book["price"])
#   print("author" in book)
# Practice 2:
#   product = {"name": "Pen", "price": 2.5}
#   product["price"] = 3.0
#   product["stock"] = 100
#   print(product)
# Big Exercise:
#   profile = {
#       "name": "Alice",
#       "age": 20,
#       "email": "alice@example.com",
#       "is_member": False,
#   }
#   print(profile["name"], profile["email"])
#   profile["is_member"] = True
#   profile["city"] = "Beijing"
#   for key, value in profile.items():
#       print(f"{key}: {value}")
