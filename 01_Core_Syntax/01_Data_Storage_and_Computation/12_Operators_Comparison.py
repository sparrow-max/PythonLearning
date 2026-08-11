"""
==================================================
第 12 课：比较运算符  |  Comparison Operators
菜单对应：menu.md 第 20 课
==================================================

【本课说明】
比较两个值的大小关系，结果永远是 True 或 False。

【本课内容】
- == != > < >= <=
- 字符串按字典序比较
- 链式比较：18 <= age <= 60

【如何使用本文件】
1. 运行本文件：uv run python 12_Operators_Comparison.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- == 比较值，is 比较身份（日常用 ==）
- 字符串比较区分大小写
- 比较结果可直接赋值给变量：is_adult = age >= 18
"""

# ===== Learn 1: Basics =====
print(5 == 5)  # True
print(5 != 5)  # False
print(5 > 3)  # True
print(5 >= 6)  # False
print(5 < 3)  # False
print(5 <= 5)  # True

# Strings compare in dictionary (alphabetical) order
print("apple" < "banana")  # True   ('a' < 'b')
print("Python" == "python")  # False  — case matters!

# ===== Practice 1 =====
# age = 17. Print whether age >= 18 (is adult?).
# Change age to 20 and print again.
# Write your code below ↓

age = 17

print(f"Is age >= 18?:{age >= 18}")

age = 20

print(f"Is age >= 18?:{age >= 18}")
# => Is age >= 18?:False
# => Is age >= 18?:True

# ===== Learn 2: Chained comparison =====
age = 25
print(18 <= age <= 60)  # True — same as: 18 <= age and age <= 60
score = 95
print(0 <= score <= 100)  # True

# ===== Practice 2 =====
# temp = 38.5. Print whether it is a fever (>= 37.5 and <= 42)
# using a chained comparison.
# Write your code below ↓

temp = 38.5

print(37.5 <= temp <= 42)

temp = 43

print(37.5 <= temp <= 42)
# => True
# => False

# ===== Learn 3: Comparing variables =====
a = 10
b = 10.0
print(a == b)  # True — values are equal (int/float compare by value)
print(a is b)  # False — "is" checks identity, not value; use ==

# ===== Practice 3 =====
# x = 7, y = 9. Print x < y, x == y, and whether x is even (x % 2 == 0).
# Write your code below ↓

x = 7

y = 9

print(x < y, x == y, x % 2 == 0, sep="\n")
# => True
# => False
# => False

# ===== Big Exercise: movie ticket =====
# age = 70. Adults (>= 18) pay 50, seniors (>= 65) pay 20.
# Print:
#   1. is adult: ...    (age >= 18)
#   2. is senior: ...   (age >= 65)
#   3. is teen: ...     (13 <= age < 18)
# Write your code below ↓

age = 70

print("is adult:", age >= 18)
print("is senior:", age >= 65)
print("is teen:", 13 <= age < 18)


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   age = 17
#   print(age >= 18)    # False
#   age = 20
#   print(age >= 18)    # True
# Practice 2:
#   temp = 38.5
#   print(37.5 <= temp <= 42)   # True
# Practice 3:
#   x, y = 7, 9
#   print(x < y)        # True
#   print(x == y)       # False
#   print(x % 2 == 0)   # False
# Big Exercise:
#   age = 70
#   print(age >= 18)        # True
#   print(age >= 65)        # True
#   print(13 <= age < 18)   # False
