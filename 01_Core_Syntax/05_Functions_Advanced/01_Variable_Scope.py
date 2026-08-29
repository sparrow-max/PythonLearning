r'''
==================================================
第 01 课：函数进阶：变量作用域  |  Functions: Variable Scope
菜单对应：menu.md 第 63 课
==================================================

【本课说明】
理解变量在哪些代码区域可见，以及函数如何访问和修改外部变量。

【本课内容】
- 局部变量
- 全局变量
- global 关键字
- nonlocal 关键字
- LEGB 查找顺序

【如何使用本文件】
1. 运行本文件：uv run python 01_Variable_Scope.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 函数内部赋值通常创建局部变量
- global 可以修改全局变量，但应谨慎使用
- 优先使用参数和返回值传递数据
'''

# ===== Learn 1: local and global variables =====
message = "global message"

def show_message():
    local_message = "local message"
    print(message)          # read the global variable
    print(local_message)    # read the local variable

show_message()
print(message)
# print(local_message)      # NameError: local_message exists only inside the function

# ===== Practice 1 =====
# Create an outside variable named language = "Python".
# Define show_language() with a local variable language = "Local".
# Print both the local value inside the function and the outside value after the call.
# Write your code below ↓


# ===== Learn 2: global and nonlocal =====
visits = 0

def record_visit():
    global visits
    visits += 1

record_visit()
record_visit()
print(visits)                # 2

# nonlocal changes a variable in an enclosing function.
def make_counter():
    count = 0

    def next_count():
        nonlocal count
        count += 1
        return count

    return next_count

counter = make_counter()
print(counter())             # 1
print(counter())             # 2

# ===== Practice 2 =====
# Define make_score_adder(start) that returns an inner function.
# Each call to the inner function should add its argument to the saved score
# and return the new score. Test it with start=10 and values 5, then 3.
# Write your code below ↓


# ===== Big Exercise: safe accumulator =====
# Define make_accumulator(start) using nonlocal:
#   1. The returned add(amount) function updates the saved total.
#   2. It returns the new total after each call.
# Create an accumulator starting at 100, add 25, then subtract 10.
# Print both results.
# Do not use a global variable.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   language = "Python"
#   def show_language():
#       language = "Local"
#       print(language)
#   show_language()
#   print(language)
# Practice 2:
#   def make_score_adder(start):
#       score = start
#       def add(points):
#           nonlocal score
#           score += points
#           return score
#       return add
#   add_score = make_score_adder(10)
#   print(add_score(5))
#   print(add_score(3))
# Big Exercise:
#   def make_accumulator(start):
#       total = start
#       def add(amount):
#           nonlocal total
#           total += amount
#           return total
#       return add
#   accumulator = make_accumulator(100)
#   print(accumulator(25))
#   print(accumulator(-10))
