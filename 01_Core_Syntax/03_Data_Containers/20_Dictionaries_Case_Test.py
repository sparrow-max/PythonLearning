r'''
==================================================
第 20 课：字典案例测试  |  Dictionaries: Case Testing
菜单对应：menu.md 第 55 课
==================================================

【本课说明】
用固定测试数据和 assert 检查字典案例的结果是否符合预期。

【本课内容】
- 预期值与实际值
- assert 断言
- 测试新增、修改、删除、查询

【如何使用本文件】
1. 运行本文件：uv run python 20_Dictionaries_Case_Test.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- assert 条件为 False 时会抛出 AssertionError
- 测试要覆盖正常结果
- 测试数据应简单且容易核对
'''

# ===== Learn 1: expected versus actual =====
inventory = {"pen": 20, "book": 10}
inventory["pen"] -= 3
actual_pen_stock = inventory["pen"]
expected_pen_stock = 17

print(actual_pen_stock)
assert actual_pen_stock == expected_pen_stock
print("Test 1 passed")

# ===== Practice 1 =====
# Given prices = {"pen": 2.5, "book": 20.0},
# calculate the price of 3 pens and assert that it equals 7.5.
# Print "Test passed" after the assertion.
# Write your code below ↓
prices = {"pen": 2.5, "book": 20.0}

total_price = prices["pen"] * 3
assert total_price == 7.5
print("Test passed")

# ===== Learn 2: test several dictionary operations =====
user = {"name": "Alice", "active": False}
user["active"] = True
assert user["active"] is True
assert "name" in user
assert user.get("missing", "default") == "default"
print("All user tests passed")

# ===== Practice 2 =====
# Test this gradebook:
#   gradebook = {"Alice": 90, "Bob": 80}
# Assert that Alice's score is 90, Bob exists, and Charlie is absent.
# Write your code below ↓

gradebook = {"Alice": 90, "Bob": 80}

assert gradebook["Alice"] == 90
assert "Bob" in gradebook
assert "Charlie" not in gradebook

print("All gradebook tests passed")

# ===== Big Exercise: inventory test suite =====
# Create inventory = {"pen": 20, "book": 10} and perform these actions:
#   1. Sell 3 pens.
#   2. Add 5 bags.
#   3. Remove books.
# Use assert to verify the final values:
#   pen == 17, bag == 5, and "book" not in inventory.
# Print "Inventory tests passed" at the end.
# Write your code below ↓

inventory = {"pen": 20, "book": 10}

inventory["pen"] -= 3

inventory["bag"] = 5

inventory.pop("book")

assert inventory["pen"] == 17
assert inventory["bag"] == 5
assert "book" not in inventory

print("Inventory tests passed")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   prices = {"pen": 2.5, "book": 20.0}
#   total = prices["pen"] * 3
#   assert total == 7.5
#   print("Test passed")
# Practice 2:
#   gradebook = {"Alice": 90, "Bob": 80}
#   assert gradebook["Alice"] == 90
#   assert "Bob" in gradebook
#   assert "Charlie" not in gradebook
#   print("Tests passed")
# Big Exercise:
#   inventory = {"pen": 20, "book": 10}
#   inventory["pen"] -= 3
#   inventory["bag"] = 5
#   inventory.pop("book")
#   assert inventory["pen"] == 17
#   assert inventory["bag"] == 5
#   assert "book" not in inventory
#   print("Inventory tests passed")
