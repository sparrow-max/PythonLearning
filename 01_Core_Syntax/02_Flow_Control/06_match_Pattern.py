r"""
==================================================
第 06 课：match 模式匹配  |  match Pattern Matching
菜单对应：menu.md 第 27 课
==================================================

【本课说明】
Python 3.10+ 的模式匹配：比 if/elif 更适合多值匹配。

【本课内容】
- match/case 基础语法与执行顺序
- 字面量匹配、`|` 或模式与 `_` 通配符
- 捕获模式与守卫条件：`case value if condition`
- 序列模式：列表/元组拆包与 `*rest`
- 映射模式：匹配字典的键和值
- match 与 if 的适用场景

【如何使用本文件】
1. 运行本文件：uv run python 06_match_Pattern.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- `match subject:` 和 `case pattern:` 后面都要写冒号
- `case _` 是默认分支，通常放在最后
- `case name` 是“捕获变量”，不是拿变量 `name` 做比较；固定值要写字符串或数字字面量
- 守卫写在模式后：`case n if n > 0:`
- 需要 Python 3.10+
"""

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

day_of_week = input("Enter a day of the week: ")

match day_of_week:
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case "Saturday" | "Sunday":
        print("Weekend")
    case _:
        print("Invalid")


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

try:
    day_number = int(input("Enter a number 1-7: "))
except ValueError:
    day_number = None  # the match below will print "Invalid"

match day_number:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid")

# ===== Learn 3: OR patterns and captured values =====
# Use | when several patterns should run the same branch.
role = "root"
match role:
    case "admin" | "root":
        print("Full access")
    case "guest":
        print("Limited access")
    case _:
        print("Unknown role")

# A name in a pattern captures the matched value.
message = ["greeting", "Alice"]
match message:
    case ["greeting", name]:
        print(f"Hello, {name}!")
    case ["farewell", name]:
        print(f"Goodbye, {name}!")
    case _:
        print("Unknown message")

# ===== Practice 3 =====
# request = ["move", "left", 3]
# Use match to handle:
#   ["move", direction, steps] -> print the direction and steps
#   ["stop"]                 -> print "Stop"
#   anything else             -> print "Invalid request"
# Write your code below ↓

request = ["move", "left", 3]

match request:
    case ["move", direction, steps]:
        print(f"Move {direction} by {steps} steps")
    case ["stop"]:
        print("Stop")
    case _:
        print("Invalid request")


# ===== Learn 4: guard conditions =====
# A guard adds an if condition after a successful pattern.
number = -4
match number:
    case 0:
        print("Zero")
    case n if n > 0:
        print(f"Positive: {n}")
    case n if n < 0:
        print(f"Negative: {n}")
    case _:
        print("Not a number")

# ===== Practice 4 =====
# score = 87. Use match with guards to print:
#   score >= 90 -> "A"
#   score >= 60 -> "Pass"
#   otherwise  -> "Fail"
# Write your code below ↓

score = 87

match score:
    case n if n>= 90:
        print("A")
    case n if n>= 60:
        print("Pass")
    case _:
        print("Fail")

# ===== Learn 5: sequence patterns and *rest =====
# Sequence patterns match the shape and unpack its elements.
command = ["move", "left", 3]
match command:
    case ["move", direction, steps]:
        print(f"Move {direction} by {steps} steps")
    case ["stop"]:
        print("Stop")
    case _:
        print("Invalid command")

numbers = [10, 20, 30, 40]
match numbers:
    case [first, *middle, last]:
        print(first)  # 10
        print(middle)  # [20, 30]
        print(last)  # 40

# ===== Practice 5 =====
# request = ["user", "Alice", "admin"]
# Use a sequence pattern to print:
#   "User Alice has role admin"
# If the shape is wrong, print "Invalid user request".
# Write your code below ↓

request = ["user", "Alice", "admin"]
match request:
    case ["user", user, role]:
        print(f"User {user} has role {role}")
    case _:
        print("Invalid user request")

# ===== Learn 6: mapping patterns (dictionaries) =====
event = {"type": "login", "user": "Alice", "ip": "127.0.0.1"}
match event:
    # "type" and "user" are keys; user captures the value.
    # Extra keys such as "ip" are allowed.
    case {"type": "login", "user": user}:
        print(f"{user} logged in")
    case {"type": "error", "code": code}:
        print(f"Error code: {code}")
    case _:
        print("Unknown event")

# Use match for fixed values or data shapes.
# For arbitrary ranges and complex boolean expressions, if is often clearer.

# ===== Practice 6 =====
# response = {"status": 404, "message": "Not Found"}
# Use mapping patterns and a guard to print:
#   status 200 with data -> "Success: ..."
#   status >= 400         -> "Request failed: ..."
#   anything else         -> "Unknown response"
# Write your code below ↓

response = {"status": 404, "message": "Not Found"}

match response:
    case {"status": 200, "message": message}:
        print(f"Success: {message}")
    case {"status": status, "message": message} if status >= 400:
        print("Request failed:"+"{"+ f"{status}: {message}"+"}")
    case _:
        print(f"Unknown response: {response}")

# ===== Big Exercise: structured calculator with match =====
# 1. Read one line such as "12 + 3" and split it into three tokens.
# 2. Use a sequence pattern [left, operator, right] to validate the shape.
# 3. Use a nested match to handle +, -, *, and /.
# 4. Handle an unknown operator, an invalid shape, and division by zero.
# Write your code below ↓
Equations = input(
    "Enter your equation（please separate operators and numbers with spaces）: "
)

match Equations.split():
    case [num1, op, num2]:
        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            print("Numbers must be valid.")
        else:
            match op:
                case "+":
                    print(num1 + num2)
                case "-":
                    print(num1 - num2)
                case "*":
                    print(num1 * num2)
                case "/" if num2 != 0:
                    print(num1 / num2)
                case "/":
                    print("Cannot divide by zero.")
                case _:
                    print("Invalid operator")
    case [num1, op, num2, *extra]:
        print("Only supports two numbers and one operator")
    case _:
        print("Invalid")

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
# Practice 3:
#   request = ["move", "left", 3]
#   match request:
#       case ["move", direction, steps]:
#           print(f"Move {direction} by {steps} steps")
#       case ["stop"]:
#           print("Stop")
#       case _:
#           print("Invalid request")
# Practice 4:
#   score = 87
#   match score:
#       case n if n >= 90:
#           print("A")
#       case n if n >= 60:
#           print("Pass")
#       case _:
#           print("Fail")
# Practice 5:
#   request = ["user", "Alice", "admin"]
#   match request:
#       case ["user", name, role]:
#           print(f"User {name} has role {role}")
#       case _:
#           print("Invalid user request")
# Practice 6:
#   response = {"status": 404, "message": "Not Found"}
#   match response:
#       case {"status": 200, "data": data}:
#           print(f"Success: {data}")
#       case {"status": status, "message": message} if status >= 400:
#           print(f"Request failed: {message}")
#       case _:
#           print("Unknown response")
# Big Exercise:
#   expression = input("Expression (e.g. 12 + 3): ")
#   match expression.split():
#       case [left, operator, right]:
#           a = float(left)
#           b = float(right)
#           match operator:
#               case "+":
#                   print(a + b)
#               case "-":
#                   print(a - b)
#               case "*":
#                   print(a * b)
#               case "/" if b != 0:
#                   print(a / b)
#               case "/":
#                   print("Cannot divide by zero")
#               case _:
#                   print("Unknown operator")
#       case _:
#           print("Invalid expression")
