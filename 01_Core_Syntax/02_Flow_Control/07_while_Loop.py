r'''
==================================================
第 07 课：while 循环语法  |  while Loop Syntax
菜单对应：menu.md 第 28 课
==================================================

【本课说明】
重复执行：只要条件为 True 就一直跑。

【本课内容】
- while 循环语法
- 计数器模式
- 死循环与 break

【如何使用本文件】
1. 运行本文件：uv run python 07_while_Loop.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 必须改变条件变量，否则死循环
- Ctrl+C 可以强制中断死循环
'''


# ===== Learn 1: while basics =====
import numbers


count = 1
while count <= 5:
    print(count)
    count += 1          # MUST update, or infinite loop!

print("Loop finished")

# ===== Practice 1 =====
# Print numbers 10 down to 1 using a while loop.
# Write your code below ↓

num = 10

while num > 0:
    print(num)
    num -= 1

# ===== Learn 2: accumulator pattern =====
total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print(f"Sum of 1-100: {total}")   # 5050

# ===== Practice 2 =====
# Ask for a number n. Use a while loop to print the sum of 1 to n.
# Write your code below ↓

n = int(input("n:"))
i = 0
t = 1
while t <= n:
   i += t
   t += 1
print(i)

# ===== Big Exercise =====
# Print the 9 times table (9x1 to 9x9) using a while loop:
#   9 x 1 = 9
#   9 x 2 = 18
#   ...
#   9 x 9 = 81
# Write your code below ↓

x = 1

while x <= 9:
    print(f'9 x {x} = {9*x}')
    x += 1

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   count = 10
#   while count >= 1:
#       print(count)
#       count -= 1
# Practice 2:
#   n = int(input("n: "))
#   total = 0
#   i = 1
#   while i <= n:
#       total += i
#       i += 1
#   print(total)
# Big Exercise:
#   i = 1
#   while i <= 9:
#       print(f"9 x {i} = {9 * i}")
#       i += 1
