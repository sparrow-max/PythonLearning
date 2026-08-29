r'''
==================================================
第 04 课：函数进阶：不定长参数  |  Functions: Variadic Arguments
菜单对应：menu.md 第 66 课
==================================================

【本课说明】
学习用 *args 和 **kwargs 接收数量不固定的位置参数与关键字参数。

【本课内容】
- *args
- **kwargs
- 参数在函数内的类型
- 调用时的 * 与 ** 解包

【如何使用本文件】
1. 运行本文件：uv run python 04_Variadic_Arguments.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- args 在函数内是 tuple
- kwargs 在函数内是 dict
- 普通参数要放在 *args 前面，**kwargs 通常放最后
'''

# ===== Learn 1: *args =====
def add_all(*numbers):
    print(type(numbers))       # tuple
    return sum(numbers)

print(add_all(1, 2, 3))
print(add_all(10, 20, 30, 40))

values = [4, 5, 6]
print(add_all(*values))         # unpack the list into positional arguments

# ===== Practice 1 =====
# Define multiply_all(*numbers) that returns the product of all numbers.
# Test it with (2, 3, 4) and with values = [5, 6] using *values.
# Write your code below ↓


# ===== Learn 2: **kwargs =====
def show_profile(**info):
    print(type(info))           # dict
    for key, value in info.items():
        print(f"{key}: {value}")

show_profile(name="Alice", age=20)

profile = {"name": "Bob", "city": "Shanghai"}
show_profile(**profile)         # unpack the dictionary into keyword arguments

# ===== Practice 2 =====
# Define print_settings(**settings) that prints each setting as
# "key = value". Call it with theme="dark", font_size=14, compact=True.
# Write your code below ↓


# ===== Learn 3: combine parameter kinds =====
def describe_order(customer, *items, **details):
    print(f"Customer: {customer}")
    print(f"Items: {items}")
    print(f"Details: {details}")

describe_order("Alice", "Pen", "Book", paid=True, city="Beijing")

# ===== Big Exercise: flexible report =====
# Define make_report(title, *lines, **metadata) that returns one string:
#   - first line: the title
#   - then every line from *lines
#   - finally each metadata entry as "key: value"
# Use "\n".join() to combine the lines.
# Call it with at least two lines and two metadata entries, then print it.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def multiply_all(*numbers):
#       result = 1
#       for number in numbers:
#           result *= number
#       return result
#   print(multiply_all(2, 3, 4))
#   values = [5, 6]
#   print(multiply_all(*values))
# Practice 2:
#   def print_settings(**settings):
#       for key, value in settings.items():
#           print(f"{key} = {value}")
#   print_settings(theme="dark", font_size=14, compact=True)
# Big Exercise:
#   def make_report(title, *lines, **metadata):
#       result = [title]
#       result.extend(lines)
#       for key, value in metadata.items():
#           result.append(f"{key}: {value}")
#       return "\\n".join(result)
#   report = make_report("Daily Report", "Task done", "Review code", author="Alice", pages=2)
#   print(report)
