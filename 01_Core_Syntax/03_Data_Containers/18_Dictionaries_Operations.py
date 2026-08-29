r"""
==================================================
第 18 课：字典 dict：常用操作  |  Dictionaries: Common Operations
菜单对应：menu.md 第 53 课
==================================================

【本课说明】
学习 get、update、setdefault、pop 等常用字典操作。

【本课内容】
- get 安全读取
- update 批量更新
- pop 与 popitem
- 嵌套字典

【如何使用本文件】
1. 运行本文件：uv run python 18_Dictionaries_Operations.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- get 找不到 key 时不会报错
- pop 删除并返回 value
- 修改嵌套字典要逐层访问
"""

# ===== Learn 1: get and update =====
config = {"theme": "dark", "language": "en", "font_size": 12}
print(config.get("theme"))
print(config.get("font_size", 14))  # default when missing

config.update({"language": "zh", "font_size": 14})
print(config)

# ===== Practice 1 =====
# Given settings = {"volume": 80}:
#   1. Read volume with get().
#   2. Read missing key "theme" with default "light".
#   3. Update settings with theme = "dark".
# Write your code below ↓

# Values may be int or str, so make the dictionary value type explicit.
settings: dict[str, int | str] = {"volume": 80}

print(settings.get("volume"))

print(settings.get("theme", "light"))

settings.update({"theme": "dark"})

print(settings)


# ===== Learn 2: remove operations =====
cart = {"apple": 3, "banana": 2, "orange": 1}
apples = cart.pop("apple")
last_key, last_quantity = cart.popitem()
print(apples)
print(last_key, last_quantity)
print(cart)

# del removes a key but does not return its value.
# del cart["banana"]

# ===== Practice 2 =====
# Given scores = {"Alice": 92, "Bob": 85, "Charlie": 88}:
#   1. Pop Bob's score and print it.
#   2. Add Diana with score 90.
#   3. Print the remaining dictionary.
# Write your code below ↓
scores = {"Alice": 92, "Bob": 85, "Charlie": 88}

bob_score = scores.pop("Bob")

scores["Diana"] = 90

print(scores)

# ===== Learn 3: nested dictionaries =====
users = {
    "alice": {"age": 20, "city": "Beijing"},
    "bob": {"age": 22, "city": "Shanghai"},
}
print(users["alice"]["city"])
users["bob"]["age"] += 1
print(users)

# ===== Big Exercise: inventory operations =====
# Given inventory = {"pen": 20, "book": 10}:
#   1. Use get() to read the stock of "bag", defaulting to 0.
#   2. Add bag with stock 5.
#   3. Sell 3 pens by decreasing the pen stock.
#   4. Remove "book" with pop() and print its removed quantity.
#   5. Print the final inventory.
# Write your code below ↓
inventory = {"pen": 20, "book": 10}

print(inventory.get("bag", 0))

inventory["bag"] = 5

inventory["pen"] -= 3

removed_book = inventory.pop("book")
print(f"Removed books: {removed_book}")

print(inventory)

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   settings = {"volume": 80}
#   print(settings.get("volume"))
#   print(settings.get("theme", "light"))
#   settings.update({"theme": "dark"})
#   print(settings)
# Practice 2:
#   scores = {"Alice": 92, "Bob": 85, "Charlie": 88}
#   print(scores.pop("Bob"))
#   scores["Diana"] = 90
#   print(scores)
# Big Exercise:
#   inventory = {"pen": 20, "book": 10}
#   print(inventory.get("bag", 0))
#   inventory["bag"] = 5
#   inventory["pen"] -= 3
#   print(f"Removed books: {inventory.pop('book')}")
#   print(inventory)
