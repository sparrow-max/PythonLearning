r'''
==================================================
第 10 课：for 循环与 range  |  for Loop with range
菜单对应：menu.md 第 31 课
==================================================

【本课说明】
range() 生成数字序列，配合 for 实现按次数循环。

【本课内容】
- range(n)：0 到 n-1
- range(a, b)：a 到 b-1
- range(a, b, step)：带步长

【如何使用本文件】
1. 运行本文件：uv run python 10_for_range.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- range 的右边界不包含（左闭右开）
- range(5) 是 0,1,2,3,4 不是 1,2,3,4,5
- 步长可以是负数（倒序）
'''


# ===== Learn 1: range(n) and range(a, b) =====
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

# ===== Practice 1 =====
# Use range to print 10, 20, 30, ..., 100.
# (hint: range(10, 101, 10))
# Write your code below ↓

for i in range(10, 101, 10):
    print(i)

# ===== Learn 2: range with step =====
for i in range(0, 10, 2):    # 0, 2, 4, 6, 8 (even numbers)
    print(i)

for i in range(10, 0, -1):   # 10, 9, 8, ..., 1 (countdown)
    print(i)

# ===== Practice 2 =====
# Use range to print the 7 times table (7x1 to 7x9).
# Write your code below ↓

for i in range(1, 10):
    print(f"7 x {i} = {7 * i}")

# ===== Big Exercise =====
# Print the full 9x9 multiplication table:
#   1x1=1
#   1x2=2  2x2=4
#   1x3=3  2x3=6  3x3=9
#   ...
# (hint: use nested for loops with range)
# Write your code below ↓

for i in range(1, 10):
    for j in range(1, i + 1):
        print(f'{j}x{i}={j*i}',end=" ")
    print()


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   for i in range(10, 101, 10):
#       print(i)
# Practice 2:
#   for i in range(1, 10):
#       print(f"7 x {i} = {7 * i}")
# Big Exercise:
#   for i in range(1, 10):
#       for j in range(1, i + 1):
#           print(f"{j}x{i}={j*i}", end="  ")
#       print()
