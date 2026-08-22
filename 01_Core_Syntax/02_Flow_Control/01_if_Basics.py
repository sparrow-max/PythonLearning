r'''
==================================================
第 01 课：if 基础语法  |  if Basics
菜单对应：menu.md 第 22 课
==================================================

【本课说明】
条件判断：满足条件才执行某段代码。

【本课内容】
- if 语句语法
- 缩进决定代码块（4 空格）
- 条件为 True 才执行

【如何使用本文件】
1. 运行本文件：uv run python 01_if_Basics.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 冒号 : 不能忘
- 缩进必须一致（4 空格）
- 条件为 False 时跳过整个块
'''


# ===== Learn 1: if statement =====
age = 18
if age >= 18:
    print("You are an adult.")
    print("You can vote.")

print("Program continues.")

# ===== Practice 1 =====
# score = 85. If score >= 60, print "Passed!".
# Write your code below ↓

score = 85
if score >= 60 :
    print("Passed!")


# ===== Learn 2: indentation matters =====
# Python uses indentation (4 spaces) to define code blocks
x = 10
if x > 5:
    print("x is big")       # inside the if block
    print("still inside")   # also inside
print("outside the block")  # outside — always runs

# ===== Practice 2 =====
# temp = 38.5. If temp >= 37.5, print "Fever!" and "See a doctor."
# Then print "Done." outside the if block.
# Write your code below ↓

temp = 38.5

if temp >= 37.5 :
    print("Fever!")
    print("See a doctor.")

print("Done.")

# ===== Big Exercise =====
# Ask the user for their age (input + int).
# If age >= 18, print "Welcome, you can enter."
# Always print "Goodbye." at the end.
# Write your code below ↓

age = input("Type your age: ")

age = int(age)

if age >= 18 :
    print("Welcome, you can enter.")

print("Goodbye.")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   score = 85
#   if score >= 60:
#       print("Passed!")
# Practice 2:
#   temp = 38.5
#   if temp >= 37.5:
#       print("Fever!")
#       print("See a doctor.")
#   print("Done.")
# Big Exercise:
#   age = int(input("Your age: "))
#   if age >= 18:
#       print("Welcome, you can enter.")
#   print("Goodbye.")
