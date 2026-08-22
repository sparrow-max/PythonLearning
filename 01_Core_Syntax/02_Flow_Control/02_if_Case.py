r'''
==================================================
第 02 课：if 案例分析  |  if Case Study
菜单对应：menu.md 第 23 课
==================================================

【本课说明】
用 if 解决实际问题：判断条件、执行对应逻辑。

【本课内容】
- 成绩是否及格
- 年龄分组
- 多条件组合（用 and/or）

【如何使用本文件】
1. 运行本文件：uv run python 02_if_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- input() 返回字符串，需 int() 转换
- 多条件用 and / or 连接
'''


# ===== Learn 1: score check =====
score = int(input("Enter your score: "))
if score >= 60:
    print("Congratulations, you passed!")
if score < 60:
    print("Try harder next time.")

# ===== Practice 1 =====
# Ask the user for their age. If age >= 65, print "Senior discount applies."
# Write your code below ↓

age = int(input("Type your age:"))

if age >= 65:
    print("Senior discount applies.")


# ===== Learn 2: multiple conditions with and =====
age = int(input("Enter age: "))
has_ticket = True
if age >= 18 and has_ticket:
    print("You may enter the venue.")

# ===== Practice 2 =====
# Ask for temperature (float). If temp > 35, print "Too hot, stay indoors."
# Write your code below ↓

temp = float(input("Enter temperature: "))

has_work = bool(int(input("Do you have work to do? (True:1/False:0): ")))

print(has_work)

print(not has_work)

if temp > 35 and (not has_work):
    print("Too hot and you have no work to do, stay indoors.")



# ===== Big Exercise =====
# A simple login check:
# 1. Ask for username and password (two inputs).
# 2. If username == "admin" AND password == "123456", print "Login successful!"
# 3. Otherwise print "Login failed."
# Write your code below ↓

username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "123456":
   print("Login successful!")
else:
   print("Login failed.")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   age = int(input("Enter age: "))
#   if age >= 65:
#       print("Senior discount applies.")
# Practice 2:
#   temp = float(input("Enter temperature: "))
#   if temp > 35:
#       print("Too hot, stay indoors.")
# Big Exercise:
#   username = input("Username: ")
#   password = input("Password: ")
#   if username == "admin" and password == "123456":
#       print("Login successful!")
#   if not (username == "admin" and password == "123456"):
#       print("Login failed.")
