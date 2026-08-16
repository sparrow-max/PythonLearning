"""
==================================================
第 13 课：逻辑运算符  |  Logical Operators
菜单对应：menu.md 第 21 课
==================================================

【本课说明】
组合多个条件进行判断。

【本课内容】
- and：两边都真才真
- or：一边真就真
- not：取反；综合案例：范围判断、闰年判断、登录验证

【如何使用本文件】
1. 运行本文件：uv run python 13_Operators_Logical.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 写范围判断时多用链式：18 <= age <= 60
- and/or/not 的结果仍是布尔值
"""

# ===== Learn 1: Truth tables =====
print(True and True)  # True
print(True and False)  # False
print(False and False)  # False
print(True or False)  # True
print(False or False)  # False
print(not True)  # False
print(not False)  # True

# ===== Practice 1 =====
# Predict, then print:
#   True and not False
#   False or not True
# Write your code below ↓

print(True and not False)

print(False or not True)

print(0 and 1 and 2 and 3)

print(1 and 2 and 3 and 4)

print(0 or 1 or 2 or 3)

print(0 or 0 or 0 or 2)
# => 0
# => 4
# => 1
# => 2

# ===== Learn 2: Range checks with and =====
score = 85
print(60 <= score < 90)  # True  (pass, not excellent)
print(score >= 90 or score < 60)  # False

# ===== Practice 2 =====
# age = 18. Print whether 18 <= age <= 60 using and.
# Change age to 61 and print again.
# Write your code below ↓

age = 18

print(18 <= age and age <= 60)

age = 61

print(18 <= age and age <= 60)

# => True
# => False
# ===== Learn 3: not + or =====
is_raining = False
print(not is_raining)  # True
weekend = "Saturday"
print(weekend == "Saturday" or weekend == "Sunday")  # True

# ===== Practice 3 =====
# is_weekend = True, is_holiday = False.
# Print "can rest":    is_weekend or is_holiday
# Print "cannot rest": not (is_weekend or is_holiday)
# Write your code below ↓

is_weekend = True
is_holiday = False
print(f"Can rest:{is_weekend or is_holiday}")
print(f"Can not rest:{not (is_weekend or is_holiday)}")
# => Can rest:True
# => Can not rest:False

# ===== Big Exercise =====
# 1. year = 2024. Print whether it is a leap year:
#    (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
# 2. username = "admin", password = "123456".
#    Print whether login succeeds (both must be correct).
# 3. a = 10. Print whether a is between 5 and 20 AND not equal to 10.
# Write your code below ↓

year = 2024
print((year % 4 == 0 and year % 100 != 0) or year % 400 == 0)  # True

username = "admin"
password = "123456"
print(username == "admin" and password == "123456")  # True

a = 10
print(5 < a < 20 and a != 10)  # False


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(True and not False)   # True
#   print(False or not True)    # False
# Practice 2:
#   age = 18
#   print(age >= 18 and age <= 60)   # True
#   age = 61
#   print(age >= 18 and age <= 60)   # False
# Practice 3:
#   is_weekend, is_holiday = True, False
#   print(is_weekend or is_holiday)          # True
#   print(not (is_weekend or is_holiday))    # False
# Big Exercise:
#   year = 2024
#   print((year % 4 == 0 and year % 100 != 0) or year % 400 == 0)  # True
#   username = "admin"
#   password = "123456"
#   print(username == "admin" and password == "123456")           # True
#   a = 10
#   print(5 < a < 20 and a != 10)            # False
