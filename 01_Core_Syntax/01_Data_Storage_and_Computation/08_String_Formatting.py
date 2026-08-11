"""
==================================================
第 08 课：字符串格式化  |  String Formatting
菜单对应：menu.md 第 16 课
==================================================

【本课说明】
把变量的值插入到字符串中，三种格式化方式。

【本课内容】
- f-string：最常用，推荐（花括号里放变量）
- .format() 方法
- % 格式化：%s %d
- 格式化输出（控制精度与对齐，f-string 和 .format() 共用 : 语法）：
    · :.2f  保留2位小数      · :>10  右对齐（宽度10）
    · :<10  左对齐            · :^10  居中对齐
    · :05d  补零（宽度5）     · :,    千分位分隔符
    · :.1%  百分比（1位小数）
1. 运行本文件：uv run python 08_String_Formatting.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 花括号里可以写表达式，如 {age + 1}
- 以后写代码优先用 f-string
- 关键：写填充字符时必须同时写对齐方式（*> 、*^），但 0 是特殊简写——单独写 0 就等于"用 0 填充"。
"""

# ===== Learn 1: f-strings =====
name = "Alice"
age = 18
print(f"My name is {name}, I am {age} years old.")

# ===== Practice 1 =====
# city = "Beijing", temperature = 25.
# Print: "Beijing: 25 degrees"
# Write your code below ↓

city = "Beijing"
temperature = 25
print(f"{city}: {temperature} degrees")


# ===== Learn 2: Expressions inside {} =====
price = 10
count = 3
print(f"Total: {price * count}")  # Total: 30
print(f"Next year: {age + 1}")

# ===== Practice 2 =====
# a = 7, b = 5. Print "7 + 5 = 12" using an f-string expression.
# Write your code below ↓

a, b = 7, 5

print(f"{a} + {b} = {a + b}")


# ===== Learn 3: .format() and % =====
print("My name is {}, I am {} years old.".format(name, age))
print("My name is %s, I am %d years old." % (name, age))

# ===== Practice 3 =====
# Rewrite Practice 1 using .format() instead of an f-string.
# Write your code below ↓

city = "Beijing"
temperature = 25
print("{}: {} degrees".format(city, temperature))

# ===== Learn 4: Format specifications (格式化输出) =====
# Control how values look inside f-strings. Same : syntax works for .format() too.

pi = 3.14159265
n = 42
big_num = 1234567
ratio = 0.856

# --- Decimal places ---
print(f"pi = {pi:.2f}")  # pi = 3.14     (2 decimal places)
print(f"pi = {pi:.4f}")  # pi = 3.1416   (4 decimal places)

# --- Alignment (width 10) ---
print(f"[{name:>10}]")  # [     Alice]  right-aligned
print(f"[{name:<10}]")  # [Alice     ]  left-aligned
print(f"[{name:^10}]")  # [  Alice   ]  center-aligned

# --- Zero padding ---
print(f"{n:05d}")  # 00042         (width 5, pad with 0)

# --- Thousands separator ---
print(f"{big_num:,}")  # 1,234,567

# --- Percentage ---
print(f"{ratio:.1%}")  # 85.6%

# --- Combined: alignment + precision ---
print(f"{pi:>10.2f}")  # '      3.14'  (width 10, right, 2 decimals)

# --- Super combined: zero-pad + precision / custom fill + align + precision ---
# Format spec ORDER:  :[fill][align][0][width][.precision][type]
print(f"{pi:08.2f}")  # 00003.14     (width 8, zero-pad, 2 decimals)
print(f"{pi:0>10.2f}")  # 0000003.14   (fill=0, right, width 10, 2 decimals)
print(f"{pi:*>10.2f}")  # ******3.14   (fill=*, right, width 10, 2 decimals)
print(f"{pi:*^10.2f}")  # ***3.14***   (fill=*, center, width 10, 2 decimals)

# --- Same format spec, three methods compared ---
print(f"{pi:.2f}")  # f-string  (recommended)
print("{:.2f}".format(pi))  # .format() (same :.2f syntax)
print("%.2f" % pi)  # % style   (different: %.2f)

# ===== Practice 4 =====
# price = 9.87654, total = 1234567, score = 0.923
# 1. Print price with 2 decimal places  -> 9.88
# 2. Print total with thousands separator -> 1,234,567
# 3. Print score as percentage with 1 decimal -> 92.3%
# Write your code below ↓

price = 9.87654

total = 1234567

score = 0.923

print(f"{price:.2f}")

print(f"{total:,}")

print(f"{score:.1%}")

print(f"{score:>10.2%}")

print(f"{score:*^10.2%}")

# ===== Big Exercise: receipt =====
# goods = "apple", price = 5.5, count = 4, total = price * count
# Print with f-strings:
#   ----------
#   goods: apple
#   price: 5.5 x 4
#   total: 22.0
#   ----------
# Write your code below ↓

goods = "apple"
price = 5.5
count = 4
total = price * count
print("   ----------")
print(f"   goods: {goods}")
print(f"   price: {price} x {count}")
print(f"   total: {total}")
print("   ----------")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   city = "Beijing"
#   temperature = 25
#   print(f"{city}: {temperature} degrees")
# Practice 2:
#   a, b = 7, 5
#   print(f"{a} + {b} = {a + b}")
# Practice 3:
#   print("{}: {} degrees".format(city, temperature))
# Practice 4:
#   price = 9.87654
#   total = 1234567
#   score = 0.923
#   print(f"{price:.2f}")       # 9.88
#   print(f"{total:,}")         # 1,234,567
#   print(f"{score:.1%}")       # 92.3%
# Big Exercise:
#   goods = "apple"
#   price = 5.5
#   count = 4
#   total = price * count
#   print("----------")
#   print(f"goods: {goods}")
#   print(f"price: {price} x {count}")
#   print(f"total: {total}")
#   print("----------")
