r"""
==================================================
第 03 课：函数进阶：默认参数  |  Functions: Default Arguments
菜单对应：menu.md 第 65 课
==================================================

【本课说明】
默认参数让函数在常见场景下可以少写参数，同时保留定制行为的能力。

调用函数时：
1. 如果调用者提供了参数，就使用调用者提供的值。
2. 如果调用者省略了参数，就使用定义函数时保存的默认值。
3. 默认表达式在执行 def 语句时计算一次，不是每次调用时重新计算。

【本课内容】
- 默认参数的定义与调用
- 位置参数、关键字参数和参数顺序
- “省略参数”与“显式传入 None”的区别
- 默认值的执行时机
- 可变默认参数的陷阱
- 用 None 创建每次调用独立的新对象

【如何使用本文件】
1. 运行本文件：uv run python 03_Default_Arguments.py
2. 先预测省略参数和传入参数时的结果，再运行示例
3. 阅读 bad_add() 的注释示例，再观察 safe_add() 连续调用时列表为什么不会共享
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 必需参数必须写在默认参数前面
- 默认值只在函数定义时计算一次
- `None` 只是一个普通实参；只有函数内部约定它表示“未提供”时才是哨兵值
- 不要直接使用 list、dict、set 作为默认值
- 可变默认值可能在多次调用之间共享状态
"""


# ===== Learn 1: a simple default value =====
# `punctuation` is used only when the caller omits that argument.
# Providing a value overrides the default; keyword syntax makes the meaning clear.
def greet(name, punctuation="!"):
    return f"Hello, {name}{punctuation}"


print(greet("Alice"))
print(greet("Bob", "."))
print(greet(name="Charlie", punctuation="!!!"))

# ===== Practice 1 =====
# First decide which call uses the default and which overrides it.
# Define power(base, exponent=2) that returns base ** exponent.
# Print power(5) and power(2, 3).
# Write your code below ↓

def power(base, exponent = 2):
    return base ** exponent

print(power(5))
print(power(2, 3))

# ===== Learn 2: default values and keyword arguments =====
def create_profile(name, city="Unknown", active=True):
    return {"name": name, "city": city, "active": active}


print(create_profile("Alice"))
print(create_profile("Bob", city="Shanghai", active=False))

# A non-default parameter must come before a default parameter.
# Python must know which required value belongs to which call.
# def wrong(default_value=1, required_value):   # SyntaxError
#     pass

# Passing None is different from omitting an argument.
# `create_profile("Diana", city=None)` would need a function design that
# explicitly allows None as a city value; it is not the same as omission.
optional_city = None
print(optional_city is None)  # True

# ===== Practice 2 =====
# Test omission, positional override, and keyword override separately.
# Define format_price(price, currency="$", decimals=2).
# Return a string such as "$12.50" using the currency and decimals arguments.
# Test the default call and a call with currency="¥".
# Write your code below ↓

def foemat_price(price, currency= "$", decimals = 2):
    return f"{currency}{price:.{decimals}f}"

print(foemat_price(12.5))
print(foemat_price(12.5, currency="¥"))

# ===== Learn 3: the mutable-default pitfall =====
# Unsafe form (do not run):
# def bad_add(item, bucket=[]):
#     bucket.append(item)
#     return bucket
#
# The default list is created once when def runs, so repeated calls share it.
# That is why bad_add("A") followed by bad_add("B") would produce
# ["A", "B"] on the second call.


# Safe form: use None as a sentinel and create a new list inside the call.
def safe_add(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


first = safe_add("A")
second = safe_add("B")
print(first)  # ["A"]
print(second)  # ["B"]

# ===== Big Exercise: configurable message =====
# Suggested plan:
#   1. Put name first because it is required.
#   2. Give greeting and ending default values in the def line.
#   3. Build and return the final string; do not print inside the function.
#   4. Make one call using both defaults and one call overriding both.
# Define build_message(name, greeting="Hello", ending="!") that returns
# "greeting, nameending".
# Call it with only a name, then customize both default parameters.
# Write your code below ↓

def build_message(name, greeting = "Hello", ending= "!"):
    return f"{greeting}, {name}{ending}"

print(build_message("Alice"))
print(build_message("Bob", greeting="Welcome", ending="."))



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
