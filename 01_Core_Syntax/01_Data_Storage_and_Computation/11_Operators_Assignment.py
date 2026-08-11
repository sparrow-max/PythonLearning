"""
==================================================
第 11 课：赋值运算符  |  Assignment Operators
菜单对应：menu.md 第 19 课
==================================================

【本课说明】
赋值运算符：普通赋值与复合赋值。

【本课内容】
- = 赋值
- 复合赋值：+= -= *= /= //= %= **=
- x += 1 等价于 x = x + 1

【如何使用本文件】
1. 运行本文件：uv run python 11_Operators_Assignment.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 写 x = x + 1 时改用 x += 1
- /= 与 //= 结果不同：/ 得浮点数，// 取整
"""

# ===== Learn 1: Compound assignment =====
x = 10
x += 5  # x = 10 + 5
print(x)  # 15
x *= 2
print(x)  # 30
x -= 8
print(x)  # 22
x //= 4
print(x)  # 5
x %= 3
print(x)  # 2

# ===== Practice 1 =====
# money = 100. Use += to add 25, then *= to double, then -= 30.
# Print after each step.
# Write your code below ↓

money = 100
print(money)
money += 25
print(money)
money *= 2
print(money)
money -= 30
print(money)

# ===== Learn 2: More shorthands =====
y = 10
y /= 4
print(y)  # 2.5  (float)
z = 3
z **= 3
print(z)  # 27

# ===== Practice 2 =====
# n = 81. Use a compound operator to get the square root of 81.
# (hint: 81 ** 0.5 is the square root)
# Write your code below ↓

n = 81
n **= 0.5
print(n)

# ===== Learn 3: Prefer shorthand =====
# Avoid "x = x + 1", prefer "x += 1"
count = 0
count += 1
print(count)  # 1

# ===== Practice 3 =====
# Rewrite these with compound operators:
#   total = total + price
#   total = total * 2
# Write your code below ↓

total = 0

price = 100

total += price

total *= 2

print(total)

# ===== Big Exercise: money counter =====
# 1. wallet = 100
# 2. earn 50, spend 30 (use += and -=)
# 3. double it with *=
# 4. print the final wallet
# 5. How many whole items of 7 can be bought? (wallet // 7)
#    How much is left? (wallet % 7)
# Write your code below ↓

wallet = 100

wallet += 50

wallet -= 30

wallet *= 2

print(wallet)

piece = wallet // 7

print(f"Can buy {piece}")

credit = wallet % 7

print(f"Have {credit} left")
# => 240
# => Can buy 34
# => Have 2 left
# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   money = 100
#   money += 25
#   print(money)    # 125
#   money *= 2
#   print(money)    # 250
#   money -= 30
#   print(money)    # 220
# Practice 2:
#   n = 81
#   n **= 0.5
#   print(n)        # 9.0
# Practice 3:
#   total += price
#   total *= 2
# Big Exercise:
#   wallet = 100
#   wallet += 50
#   wallet -= 30
#   wallet *= 2
#   print(wallet)           # 240
#   print(wallet // 7)      # 34
#   print(wallet % 7)       # 2
