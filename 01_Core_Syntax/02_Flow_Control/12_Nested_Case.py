r'''
==================================================
第 12 课：嵌套循环案例  |  Nested Loops Case
菜单对应：menu.md 第 33 课
==================================================

【本课说明】
用嵌套循环解决实际问题：找素数、乘法表、图形。

【本课内容】
- 判断素数（内层循环试除）
- 打印各种图形

【如何使用本文件】
1. 运行本文件：uv run python 12_Nested_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 素数：只能被 1 和自身整除
- 1 不是素数
- 用 break 提前结束内层循环
'''


# ===== Learn 1: find prime numbers =====
for num in range(2, 20):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")     # 2 3 5 7 11 13 17 19

# ===== Practice 1 =====
# Ask the user for n. Print all prime numbers from 2 to n.
# Write your code below ↓

n = int(input("n:"))

for num in range(2, n+1):
    is_prime = True
    for i in range (2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num,end=", ")

# ===== Learn 2: right triangle of stars =====
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

# ===== Practice 2 =====
# Print an inverted right triangle (5 rows):
#   *****
#   ****
#   ***
#   **
#   *
# Write your code below ↓

for i in range(5):
    for j in range(5-i):
        print("*",end="")
    print()

# ===== Big Exercise =====
# Print a hollow square of stars (side length 5):
#   *****
#   *   *
#   *   *
#   *   *
#   *****
# (hint: first/last row = all stars; other rows = star + spaces + star)
# Write your code below ↓

size = 5
for i in range(size):
    for j in range(size):
        if i == 0 or i == size - 1 or j == 0 or j == size - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   n = int(input("n: "))
#   for num in range(2, n + 1):
#       is_prime = True
#       for i in range(2, num):
#           if num % i == 0:
#               is_prime = False
#               break
#       if is_prime:
#           print(num, end=" ")
# Practice 2:
#   for i in range(5, 0, -1):
#       for j in range(i):
#           print("*", end="")
#       print()
# Big Exercise:
#   size = 5
#   for i in range(size):
#       for j in range(size):
#           if i == 0 or i == size - 1 or j == 0 or j == size - 1:
#               print("*", end="")
#           else:
#               print(" ", end="")
#       print()
