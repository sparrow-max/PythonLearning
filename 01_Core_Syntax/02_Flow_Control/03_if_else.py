r'''
==================================================
第 03 课：if...else 进阶  |  if...else
菜单对应：menu.md 第 24 课
==================================================

【本课说明】
二选一：条件为 True 走 if，False 走 else。

【本课内容】
- if...else 语法
- 奇偶判断（% 2）
- 正负数判断

【如何使用本文件】
1. 运行本文件：uv run python 03_if_else.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- else 不写条件，直接冒号
- if 和 else 只有一个分支会执行
'''


# ===== Learn 1: if...else syntax =====
age = 16
if age >= 18:
    print("Adult")
else:
    print("Minor")

# ===== Practice 1 =====
# Ask for a number. If it is even (num % 2 == 0), print "Even".
# Otherwise print "Odd".
# Write your code below ↓

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# ===== Learn 2: positive / negative / zero =====
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
else:
    print("Zero or negative")

# ===== Practice 2 =====
# Ask for score. If score >= 60 print "Pass", else print "Fail".
# Write your code below ↓

score = int(input("Enter score:"))

if score >= 60:
    print("pass")
else:
    print("Fail")

# ===== Big Exercise =====
# A simple shop discount:
# 1. Ask for the total price (float).
# 2. If price >= 100, discount 20% (price *= 0.8).
# 3. Else, no discount.
# 4. Print the final price.
# Write your code below ↓

total_price = float(input("Total price:"))

discount = 1

if total_price >= 100:
    discount = 0.2
    print(f'Your discount is {discount:.0%}')
    total_price *= discount
else:
    print('You don`t get a discount')

print(f'Your total price is {total_price:.2f}')

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   num = int(input("Enter a number: "))
#   if num % 2 == 0:
#       print("Even")
#   else:
#       print("Odd")
# Practice 2:
#   score = int(input("Enter score: "))
#   if score >= 60:
#       print("Pass")
#   else:
#       print("Fail")
# Big Exercise:
#   price = float(input("Total price: "))
#   if price >= 100:
#       price *= 0.8
#   print(f"Final price: {price}")
