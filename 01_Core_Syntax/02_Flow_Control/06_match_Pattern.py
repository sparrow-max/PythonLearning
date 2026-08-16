r'''
==================================================
第 06 课：match 模式匹配  |  match Pattern Matching
菜单对应：menu.md 第 27 课
==================================================

【本课说明】
Python 3.10+ 的模式匹配：比 if/elif 更适合多值匹配。

【本课内容】
- match/case 基础语法
- case _ 通配符（匹配所有）
- 匹配字面量值

【如何使用本文件】
1. 运行本文件：uv run python 06_match_Pattern.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- match 后面跟变量名，没有冒号在 match 行——不对，match 行也有冒号
- case _ 是默认分支（类似 else）
- 需要 Python 3.10+
'''


# ===== Learn 1: match/case basics =====
command = "start"

match command:
    case "start":
        print("Starting...")
    case "stop":
        print("Stopping...")
    case "pause":
        print("Paused.")
    case _:
        print("Unknown command")

# ===== Practice 1 =====
# Ask the user for a day of the week (e.g. "Monday").
# Use match to print: "Weekday" for Mon-Fri, "Weekend" for Sat/Sun,
# "Invalid" for anything else.
# Write your code below ↓


# ===== Learn 2: matching numbers =====
status_code = 404

match status_code:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case 500:
        print("Server Error")
    case _:
        print("Unknown status")

# ===== Practice 2 =====
# Ask for a number 1-7. Use match to print the day name:
#   1 Monday, 2 Tuesday, ... 7 Sunday, else "Invalid"
# Write your code below ↓


# ===== Big Exercise: simple calculator with match =====
# 1. Ask for two numbers and an operator.
# 2. Use match/case to compute the result (+, -, *, /).
# 3. case _ for unknown operators.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   day = input("Day: ")
#   match day:
#       case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
#           print("Weekday")
#       case "Saturday" | "Sunday":
#           print("Weekend")
#       case _:
#           print("Invalid")
# Practice 2:
#   n = int(input("Number 1-7: "))
#   match n:
#       case 1: print("Monday")
#       case 2: print("Tuesday")
#       case 3: print("Wednesday")
#       case 4: print("Thursday")
#       case 5: print("Friday")
#       case 6: print("Saturday")
#       case 7: print("Sunday")
#       case _: print("Invalid")
# Big Exercise:
#   a = float(input("First: "))
#   op = input("Operator: ")
#   b = float(input("Second: "))
#   match op:
#       case "+": print(a + b)
#       case "-": print(a - b)
#       case "*": print(a * b)
#       case "/": print(a / b)
#       case _: print("Unknown operator")
