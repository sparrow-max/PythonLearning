r'''
==================================================
第 05 课：if 综合案例  |  if Comprehensive
菜单对应：menu.md 第 26 课
==================================================

【本课说明】
综合运用 if / elif / else + 逻辑运算解决实际问题。

【本课内容】
- 闰年判断（and + or 组合）
- 嵌套 if（if 里套 if）

【如何使用本文件】
1. 运行本文件：uv run python 05_if_Comprehensive.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 嵌套 if 注意缩进层级
- 复杂条件用括号提高可读性
'''


# ===== Learn 1: leap year =====
year = 2024
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# ===== Practice 1 =====
# Ask the user for a year. Print whether it is a leap year.
# Write your code below ↓

year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0 ) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# ===== Learn 2: nested if =====
age = 20
has_id = True
if age >= 18:
    if has_id:
        print("Welcome in!")
    else:
        print("Need ID to enter.")
else:
    print("Too young.")

# ===== Practice 2 =====
# Ask for score (0-100). Nested check:
#   If score >= 60: if score >= 90 print "Excellent", else print "Passed"
#   Else: print "Failed"
# Write your code below ↓

score = int(input("Your score"))

if score >= 60:
    if score >= 90:
        print("Excellent")
    else:
        print("Passed")
else:
    print("Failed")

# ===== Big Exercise: simple calculator =====
# 1. Ask for two numbers and an operator (+, -, *, /).
# 2. Use if/elif/else to compute and print the result.
# 3. If operator is "/" and the second number is 0, print "Cannot divide by zero."
# Write your code below ↓

Equations = input("Enter your equation（please separate operators and numbers with spaces）: ")

a, op, b ,*extra = Equations.split()
if extra:
    print("Only supports two numbers and one operator.")
else:
    a = float(a)
    b = float(b)
    if op == "+":
        print(f'Answer:{a + b}')
    elif op == "-":
        print(f'Answer:{a - b}')
    elif op == "*":
        print(f'Answer:{a * b}')
    elif op == "/":
        if b == 0:
            print("Cannot divide by zero.")
        else:
            print(f'Answer:{a / b}')
    else:
        print("Invalid operator.")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   year = int(input("Year: "))
#   if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#       print("Leap year")
#   else:
#       print("Not a leap year")
# Practice 2:
#   score = int(input("Score: "))
#   if score >= 60:
#       if score >= 90:
#           print("Excellent")
#       else:
#           print("Passed")
#   else:
#       print("Failed")
# Big Exercise:
#   a = float(input("First number: "))
#   op = input("Operator (+,-,*,/): ")
#   b = float(input("Second number: "))
#   if op == "+":
#       print(a + b)
#   elif op == "-":
#       print(a - b)
#   elif op == "*":
#       print(a * b)
#   elif op == "/":
#       if b == 0:
#           print("Cannot divide by zero.")
#       else:
#           print(a / b)
#   else:
#       print("Unknown operator")
