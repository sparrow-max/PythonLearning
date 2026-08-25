r'''
==================================================
第 06 课：列表案例二：解包  |  Lists: Case Study 2 and Unpacking
菜单对应：menu.md 第 41 课
==================================================

【本课说明】
学习把列表中的多个元素一次分配给多个变量。

【本课内容】
- 普通解包
- 星号解包 *rest
- 变量交换
- 嵌套数据解包

【如何使用本文件】
1. 运行本文件：uv run python 06_Lists_Case_2_Unpacking.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 变量数量必须匹配元素数量
- 星号变量收集剩余元素并得到列表
- 一个解包表达式中通常只能有一个星号变量
'''

# ===== Learn 1: ordinary unpacking =====
colors = ["red", "green", "blue"]
first, second, third = colors
print(first, second, third)

# Swapping values needs no temporary variable.
a = 10
b = 20
a, b = b, a
print(a, b)

# ===== Practice 1 =====
# Unpack point = [10, 20] into x and y, then print them.
# Swap left = "L" and right = "R" using one assignment statement.
# Write your code below ↓

x, y = [10, 20]

print(x, y)

left, right = ["L", "R"]

left, right = right, left

print(left, right)

# ===== Learn 2: starred unpacking =====
numbers = [1, 2, 3, 4, 5]
head, *middle, tail = numbers
print(head)       # 1
print(middle)     # [2, 3, 4]
print(tail)       # 5

first, *rest = numbers
print(first, rest)

# ===== Practice 2 =====
# Given scores = [95, 88, 76, 90, 83]:
#   1. Unpack the first score, the middle scores, and the last score.
#   2. Print the three variables.
# Write your code below ↓

scores = [95, 88, 76, 90, 83]

first, *middle, last = scores

print(first, middle, last)

# ===== Learn 3: unpack nested records =====
student = ["Alice", [90, 95, 88]]
name, scores = student
first_score, *other_scores = scores
print(name, first_score, other_scores)

# ===== Big Exercise: order parser =====
# Given order = ["ORD-1001", "Alice", "Keyboard", 2, 49.9]:
# unpack it into order_id, customer, product, quantity, unit_price.
# Calculate and print the total price and a readable receipt line.
# Write your code below ↓

order = ["ORD-1001", "Alice", "Keyboard", 2, 49.9]

order_id, customer, product, quantity, unit_price = order

total = quantity * unit_price

print(f"Order ID: {order_id}\nCustomer: {customer}\nProduct: {product}\nQuantity: {quantity}\nUnit Price: {unit_price}\nTotal: {total}")


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   point = [10, 20]
#   x, y = point
#   print(x, y)
#   left, right = "L", "R"
#   left, right = right, left
#   print(left, right)
# Practice 2:
#   scores = [95, 88, 76, 90, 83]
#   first, *middle, last = scores
#   print(first, middle, last)
# Big Exercise:
#   order = ["ORD-1001", "Alice", "Keyboard", 2, 49.9]
#   order_id, customer, product, quantity, unit_price = order
#   total = quantity * unit_price
#   print(f"{order_id}: {customer} bought {quantity} {product}")
#   print(f"Total: {total:.2f}")
