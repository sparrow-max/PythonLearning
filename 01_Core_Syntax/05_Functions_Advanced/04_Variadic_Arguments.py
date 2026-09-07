r"""
==================================================
第 04 课：函数进阶：不定长参数  |  Functions: Variadic Arguments
菜单对应：menu.md 第 66 课
==================================================

【本课说明】
当函数接收的参数数量不固定时，可以使用 *args 和 **kwargs。

要区分两个方向：
- 定义函数时的 `*args` / `**kwargs` 是“收集”：把多个实参打包成一个容器。
- 调用函数时的 `*values` / `**settings` 是“展开”：把容器拆成多个实参。

【本课内容】
- *args：收集任意数量的位置参数，函数内得到 tuple
- **kwargs：收集任意数量的关键字参数，函数内得到 dict
- 普通参数、*args、**kwargs 的排列顺序
- 调用时使用 * 和 ** 解包
- 什么时候应该使用不定长参数

【如何使用本文件】
1. 运行本文件：uv run python 04_Variadic_Arguments.py
2. 先画出“实参 → args/kwargs → 函数体”的数据流，再运行示例
3. 注意定义时的星号和调用时的星号方向相反：一个是收集，一个是展开
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- `args` 在函数内是 tuple，`kwargs` 在函数内是 dict
- 普通参数要放在 *args 前面，**kwargs 通常放最后
- `operation(*values)` 与 `operation(values)` 完全不同
- **kwargs 的字典 key 必须是合法的关键字参数名称
- 不要为了“看起来灵活”而滥用不定长参数
"""


# ===== Learn 1: *args =====
# During the call add_all(1, 2, 3), Python packs the three positional
# arguments into one tuple: numbers == (1, 2, 3).
# With no extra arguments, numbers would simply be an empty tuple ().
def add_all(*numbers):
    print(type(numbers))  # tuple
    return sum(numbers)


print(add_all(1, 2, 3))
print(add_all(10, 20, 30, 40))

values = [4, 5, 6]
print(add_all(*values))  # unpack the list into positional arguments

# ===== Practice 1 =====
# First remember that numbers will be a tuple inside the function.
# Initialize the product to 1, loop through numbers, and multiply each value.
# Define multiply_all(*numbers) that returns the product of all numbers.
# Test it with (2, 3, 4) and with values = [5, 6] using *values.
# Write your code below ↓


def multiply_all(*numbers):
    multiply = 1
    for num in numbers:
        multiply *= num
    return multiply


print(multiply_all(2, 3, 4))

value = [5, 6]

print(multiply_all(*value))


# ===== Learn 2: **kwargs =====
# Keyword arguments are collected by name. For example,
# show_profile(name="Alice", age=20) creates info == {"name": "Alice", "age": 20}.
def show_profile(**info):
    print(type(info))  # dict
    for key, value in info.items():
        print(f"{key}: {value}")


show_profile(name="Alice", age=20)

profile = {"name": "Bob", "city": "Shanghai"}
show_profile(**profile)  # unpack the dictionary into keyword arguments

# ===== Practice 2 =====
# Inside the function, settings is a dictionary. Iterate through .items()
# to receive each key and value.
# Define print_settings(**settings) that prints each setting as
# "key = value". Call it with theme="dark", font_size=14, compact=True.
# Write your code below ↓


def print_settings(**settings):
    for key, value in settings.items():
        print(f"{key} = {value}")


print_settings(theme="dark", font_size=14, compact=True)


# ===== Learn 3: combine parameter kinds =====
# customer receives the first required argument, items collects the remaining
# positional arguments, and details collects named arguments.
def describe_order(customer, *items, **details):
    print(f"Customer: {customer}")
    print(f"Items: {items}")
    print(f"Details: {details}")


describe_order("Alice", "Pen", "Book", paid=True, city="Beijing")

# ===== Big Exercise: flexible report =====
# Suggested plan:
#   1. Start with result = [title].
#   2. Extend result with the tuple lines.
#   3. Loop through metadata.items() and append formatted strings.
#   4. Return "\\n".join(result), then print the returned report.
# Define make_report(title, *lines, **metadata) that returns one string:
#   - first line: the title
#   - then every line from *lines
#   - finally each metadata entry as "key: value"
# Use "\n".join() to combine the lines.
# Call it with at least two lines and two metadata entries, then print it.
# Write your code below ↓


def make_report(title, *lines, **metadata):
    result = [title]
    result.extend(lines)
    for key, value in metadata.items():
        result.append(f"{key}: {value}")
    return "\n".join(result)


report = make_report("My Report", "Line 1", "Line 2", key1="value1", key2="value2")
print(report)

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
