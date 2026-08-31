r"""
==================================================
第 01 课：函数进阶：变量作用域  |  Functions: Variable Scope
菜单对应：menu.md 第 63 课
==================================================

【本课说明】
理解变量在哪些代码区域可见，以及函数如何访问和修改外部变量。

变量名不是“到处都能使用”的：它只能在自己所属的作用域中被查找。Python 查找一个名称时通常遵循 LEGB 顺序：
- Local：当前函数内部
- Enclosing：外层函数内部
- Global：当前模块顶层
- Built-in：Python 内置名称，例如 len、print

函数中的参数和赋值语句会创建局部名称；局部名称可以遮蔽外层同名名称，但不会自动修改外层绑定。

【本课内容】
- Local、Enclosing、Global、Built-in（LEGB）
- 局部变量与全局变量
- global 关键字：修改模块级变量
- nonlocal 关键字：修改外层函数变量
- 为什么优先使用参数和返回值

【如何使用本文件】
1. 运行本文件：uv run python 01_Variable_Scope.py
2. 先阅读每个 Learn 区标出的“名称在哪里查找”，再运行代码验证
3. 对每个 Practice，分别预测函数调用前、函数内部和调用后的变量值
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 函数内部出现赋值时，默认会把该名称当作局部变量
- 读取全局变量不需要 global；修改全局变量才需要 global
- global 和 nonlocal 能解决问题，但过度使用会让数据流难以追踪
- 优先用参数和 return 传递数据，通常更容易测试和复用
"""

# ===== Learn 1: local and global variables =====
# The module-level name `message` belongs to the global scope.
# The name `local_message` exists only during one call to show_message().
message = "global message"


def show_message():
    local_message = "local message"
    print(message)  # read the global variable
    print(local_message)  # read the local variable


show_message()
print(message)
# print(local_message)      # NameError: local_message exists only inside the function

# ===== Practice 1 =====
# Create an outside variable named language = "Python".
# Define show_language() with a local variable language = "Local".
# Print both the local value inside the function and the outside value after the call.
# Write your code below ↓

language = "Python"


def show_language():
    language = "local"
    print(f"inside:{language}")


show_language()

print(f"outside:{language}")

# ===== Learn 2: global and nonlocal =====
# Reading an outer variable is allowed, but assigning to a name inside a
# function normally makes that name local. `global` explicitly selects the
# module-level binding so that this function can update it.
visits = 0


def record_visit():
    global visits
    visits += 1


record_visit()
record_visit()
print(visits)  # 2


# `nonlocal` selects a variable in the nearest enclosing function scope.
# It is not the same as global: each call to make_counter() gets its own count.
def make_counter():
    count = 0

    def next_count():
        nonlocal count
        count += 1
        return count

    return next_count


counter = make_counter()
print(counter())  # 1
print(counter())  # 2

# ===== Practice 2 =====
# Define make_score_adder(start) that returns an inner function.
# Each call to the inner function should add its argument to the saved score
# and return the new score. Test it with start=10 and values 5, then 3.
# Write your code below ↓


def make_score_adder(start):
    score = start

    def score_adder(addend):
        nonlocal score
        score += addend
        return score

    return score_adder


adder = make_score_adder(10)

print(adder(5))
print(adder(3))

# ===== Big Exercise: safe accumulator =====
# Define make_accumulator(start) using nonlocal:
#   1. The returned add(amount) function updates the saved total.
#   2. It returns the new total after each call.
# Suggested plan:
#   1. Keep total in the outer function, not in a global variable.
#   2. Define an inner add(amount) function.
#   3. Use nonlocal total before changing it.
#   4. Return the new total and print both calls.
# Create an accumulator starting at 100, add 25, then subtract 10.
# Print both results.
# Do not use a global variable.
# Write your code below ↓


def make_accumulator(start):
    total = start

    def add(amount):
        nonlocal total
        total += amount
        return total

    return add


accumulator = make_accumulator(100)

print(accumulator(25))
print(accumulator(-10))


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
