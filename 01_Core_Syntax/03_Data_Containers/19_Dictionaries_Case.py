r'''
==================================================
第 19 课：字典案例实现  |  Dictionaries: Case Implementation
菜单对应：menu.md 第 54 课
==================================================

【本课说明】
综合使用字典实现一个简单的商品库存和成绩管理场景。

【本课内容】
- 字典保存记录
- 新增、修改、删除、查询
- 遍历 items

【如何使用本文件】
1. 运行本文件：uv run python 19_Dictionaries_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先设计 key 和 value 的含义
- 修改前确认 key 存在
- 遍历时使用 key、value 两个变量
'''

# ===== Learn 1: product inventory =====
inventory = {
    "pen": {"price": 2.5, "stock": 100},
    "book": {"price": 20.0, "stock": 30},
}

for name, info in inventory.items():
    print(f"{name}: price={info['price']}, stock={info['stock']}")

# ===== Practice 1 =====
# Create a gradebook dictionary mapping names to scores.
# Print every student's name and score, then add a new student.
# Write your code below ↓

gradebook = {"Alice":97.5, "Bob": 88.0, "Charlie": 92.0}

for name, score in gradebook.items():
    print(f"{name}: score={score}")

gradebook["David"] = 85.0

for name, score in gradebook.items():
    print(f"{name}: score={score}")


# ===== Learn 2: update a record =====
inventory["pen"]["stock"] -= 5
inventory["book"]["price"] = 18.0
inventory["bag"] = {"price": 49.9, "stock": 10}
print(inventory)

# ===== Practice 2 =====
# Given employees = {"Alice": "Developer", "Bob": "Designer"}:
# change Bob's role, add Charlie, and print all records.
# Write your code below ↓

employees = {"Alice": "Developer", "Bob": "Designer"}

employees["Bob"] = "Product Designer"
employees["Charlie"] = "Tester"

for name, role in employees.items():
    print(f"{name}: role={role}")


# ===== Big Exercise: gradebook manager =====
# Build a gradebook:
#   gradebook = {
#       "Alice": {"math": 90, "english": 95},
#       "Bob": {"math": 72, "english": 80},
#   }
#   1. Add Charlie with two scores.
#   2. Update Bob's math score to 78.
#   3. Print each student's average.
#   4. Print students whose average is at least 90.
# Write your code below ↓


gradebook = {
    "Alice": {"math": 90, "english": 95},
    "Bob": {"math": 72, "english": 80},
}

gradebook["Charlie"] = {"math": 88, "english": 90}

gradebook["Bob"].update({"math": 78})

for name, scores in gradebook.items():
    average = sum(scores.values()) / len(scores)
    print(f"{name}: average={average:.1f}")
    if average >= 90:
        print(f"Excellent: {name}")



# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   gradebook = {"Alice": 92, "Bob": 85}
#   for name, score in gradebook.items():
#       print(name, score)
#   gradebook["Charlie"] = 88
#   print(gradebook)
# Practice 2:
#   employees = {"Alice": "Developer", "Bob": "Designer"}
#   employees["Bob"] = "Product Designer"
#   employees["Charlie"] = "Tester"
#   for name, role in employees.items():
#       print(name, role)
# Big Exercise:
#   gradebook = {
#       "Alice": {"math": 90, "english": 95},
#       "Bob": {"math": 72, "english": 80},
#   }
#   gradebook["Charlie"] = {"math": 96, "english": 94}
#   gradebook["Bob"]["math"] = 78
#   for name, scores in gradebook.items():
#       average = sum(scores.values()) / len(scores)
#       print(f"{name}: {average:.1f}")
#       if average >= 90:
#           print(f"Excellent: {name}")
