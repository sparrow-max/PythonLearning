r'''
==================================================
第 03 课：函数进阶：默认参数  |  Functions: Default Arguments
菜单对应：menu.md 第 65 课
==================================================

【本课说明】
学习调用时省略参数的默认值，以及可变默认参数的常见陷阱。

【本课内容】
- 默认参数语法
- 位置参数与关键字参数
- 默认参数的执行时机
- None 哨兵值

【如何使用本文件】
1. 运行本文件：uv run python 03_Default_Arguments.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 必需参数必须写在默认参数前面
- 默认值只在函数定义时计算一次
- 不要直接使用可变对象作为默认值
'''

# ===== Learn 1: a simple default value =====
def greet(name, punctuation="!"):
    return f"Hello, {name}{punctuation}"

print(greet("Alice"))
print(greet("Bob", "."))
print(greet(name="Charlie", punctuation="!!!"))

# ===== Practice 1 =====
# Define power(base, exponent=2) that returns base ** exponent.
# Print power(5) and power(2, 3).
# Write your code below ↓


# ===== Learn 2: default values and keyword arguments =====
def create_profile(name, city="Unknown", active=True):
    return {"name": name, "city": city, "active": active}

print(create_profile("Alice"))
print(create_profile("Bob", city="Shanghai", active=False))

# A non-default parameter must come before a default parameter.
# def wrong(default_value=1, required_value):   # SyntaxError
#     pass

# ===== Practice 2 =====
# Define format_price(price, currency="$", decimals=2).
# Return a string such as "$12.50" using the currency and decimals arguments.
# Test the default call and a call with currency="¥".
# Write your code below ↓


# ===== Learn 3: the mutable-default pitfall =====
def bad_add(item, bucket=[]):
    # This list is shared by calls. Avoid this pattern in real code.
    bucket.append(item)
    return bucket

print(bad_add("A"))
print(bad_add("B"))          # ["A", "B"]: the old value remains

# Use None to create a fresh list for each call.
def safe_add(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(safe_add("A"))
print(safe_add("B"))          # ["B"]

# ===== Big Exercise: configurable message =====
# Define build_message(name, greeting="Hello", ending="!") that returns
# "greeting, nameending".
# Call it with only a name, then customize both default parameters.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def power(base, exponent=2):
#       return base ** exponent
#   print(power(5))
#   print(power(2, 3))
# Practice 2:
#   def format_price(price, currency="$", decimals=2):
#       return f"{currency}{price:.{decimals}f}"
#   print(format_price(12.5))
#   print(format_price(12.5, currency="¥"))
# Big Exercise:
#   def build_message(name, greeting="Hello", ending="!"):
#       return f"{greeting}, {name}{ending}"
#   print(build_message("Alice"))
#   print(build_message("Bob", greeting="Welcome", ending="."))
