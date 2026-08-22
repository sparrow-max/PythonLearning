r'''
==================================================
第 11 课：嵌套循环  |  Nested Loops
菜单对应：menu.md 第 32 课
==================================================

【本课说明】
循环里面套循环：外层每走一步，内层走完整圈。

【本课内容】
- 嵌套 for 基本结构
- 外层控制行，内层控制列

【如何使用本文件】
1. 运行本文件：uv run python 11_Nested_Loops.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 内层循环完整跑完，外层才进一步
- 缩进决定嵌套层级
- 嵌套层数不宜过多（通常 2 层）
'''


# ===== Learn 1: nested for basics =====
for i in range(1, 4):         # outer loop: i = 1, 2, 3
    for j in range(1, 4):     # inner loop: j = 1, 2, 3
        print(f"({i},{j})", end="  ")
    print()                   # new line after each row

# ===== Practice 1 =====
# Print a 3x5 grid of stars (*) using nested loops:
#   *****
#   *****
#   *****
# Write your code below ↓

for i in range(3):
    for j in range(5):
        print("*", end="")
    print()

# ===== Learn 2: multiplication table =====
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}x{i}={j*i}", end="  ")
    print()

# ===== Practice 2 =====
# Print a triangle of numbers:
#   1
#   1 2
#   1 2 3
#   1 2 3 4
#   1 2 3 4 5
# Write your code below ↓

for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

# ===== Big Exercise =====
# Print a diamond pattern of stars (height 5 rows, widest in the middle):
#     *
#    ***
#   *****
#    ***
#     *
# Write your code below ↓

n = 3

for i in range(1, 6):
    bias = abs(n - i)
    for j in range(1, 6):
        if 5 - bias >= j >= bias + 1:
            print("*",end="")
        else:
            print(" ", end="")
    print()


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   for i in range(3):
#       for j in range(5):
#           print("*", end="")
#       print()
# Practice 2:
#   for i in range(1, 6):
#       for j in range(1, i + 1):
#           print(j, end=" ")
#       print()
# Big Exercise:
#   n = 3
#   for i in range(1, n + 1):
#       print(" " * (n - i) + "*" * (2 * i - 1))
#   for i in range(n - 1, 0, -1):
#       print(" " * (n - i) + "*" * (2 * i - 1))
