"""
==================================================
第 10 课：算术运算符  |  Arithmetic Operators
菜单对应：menu.md 第 18 课
==================================================

【本课说明】
数字的四则运算与进阶运算。

【本课内容】
- + - * /（/ 的结果永远是浮点数）
- // 整除、% 取余、** 幂
- 优先级：** 高于 * / // % 高于 + -，括号最高

【如何使用本文件】
1. 运行本文件：uv run python 10_Operators_Arithmetic.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 10 / 2 结果是 5.0 不是 5
- a % b == 0 表示 a 能被 b 整除
- -3 ** 2 结果是 -9
"""

# ===== Learn 1: + - * / =====
print(10 + 3)  # 13
print(10 - 3)  # 7
print(10 * 3)  # 30
print(10 / 3)  # 3.333...  division is always float
print(10 / 2)  # 5.0        even when it divides evenly

# ===== Practice 1 =====
# Compute and print: 25 + 17, 100 - 37, 8 * 12, 9 / 4
# Write your code below ↓

print(25 + 17)
print(100 - 37)
print(8 * 12)
print(9 / 4)

# ===== Learn 2: // % ** =====
print(10 // 3)  # 3   floor division: drops the remainder
print(10 % 3)  # 1   remainder
print(2**10)  # 1024  power
print(10 % 2)  # 0   even number -> remainder 0

# ===== Practice 2 =====
# Compute and print: 17 // 5, 17 % 5, 7 ** 3
# Write your code below ↓

print(17 // 5)
print(17 % 5)
print(7 ** 3)


# ===== Learn 3: Precedence and parentheses =====
print(2 + 3 * 4)  # 14   (3*4 first)
print((2 + 3) * 4)  # 20   parentheses win
print(2**3 * 2)  # 16   (** before *)
print(-(3**2))  # -9   (** binds tighter than unary minus)

# ===== Practice 3 =====
# Predict, then print: 1 + 2 ** 3 * 2   and   (1 + 2) ** 2
# Write your code below ↓
print("Practice 3:\nPrediction: 17 and 9")

# ===== Big Exercise =====
# a = 17, b = 5.
# 1. Print the results of + - * / // % **
# 2. Print whether a is divisible by b (a % b == 0)
# 3. Print the average of 3 scores: 85, 92, 78 (sum / count)
# Write your code below ↓

a = 17
b = 5
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)
print(a % b == 0)  # False
print((85 + 92 + 78) / 3)  # 85.0

print(f"浮点数精度损失：0.5 - 0.4 = {0.5 - 0.4}")
# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(25 + 17, 100 - 37, 8 * 12, 9 / 4)
# Practice 2:
#   print(17 // 5)      # 3
#   print(17 % 5)       # 2
#   print(7 ** 3)       # 343
# Practice 3:
#   print(1 + 2 ** 3 * 2)      # 17
#   print((1 + 2) ** 2)        # 9
# Big Exercise:
#   a, b = 17, 5
#   print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)
#   print(a % b == 0)          # False
#   print((85 + 92 + 78) / 3)  # 85.0
