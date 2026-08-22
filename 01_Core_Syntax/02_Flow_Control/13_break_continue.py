r'''
==================================================
第 13 课：break 与 continue  |  break and continue
菜单对应：menu.md 第 34 课
==================================================

【本课说明】
控制循环流程：break 跳出，continue 跳过。

【本课内容】
- break：立刻结束整个循环
- continue：跳过本次，进入下一次
- else 子句（循环正常结束才执行）

【如何使用本文件】
1. 运行本文件：uv run python 13_break_continue.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- break 只跳出最近一层循环
- continue 后面的代码本次不执行
- for...else：循环没被 break 才走 else
'''


# ===== Learn 1: break =====
for i in range(1, 10):
    if i == 5:
        break               # loop stops at 5
    print(i)
print("Done")

# ===== Practice 1 =====
# Keep asking the user for numbers. If they enter 0, stop.
# Print the sum of all entered numbers.
# Write your code below ↓

num = int(input("Enter your num:"))
total = 0
while num != 0:
    total += num
    num = int(input("Enter your num:"))

print(f"Total: {total}")

# ===== Learn 2: continue =====
for i in range(1, 10):
    if i % 2 == 0:
        continue            # skip even numbers
    print(i)                # prints 1, 3, 5, 7, 9

# ===== Practice 2 =====
# Print numbers 1-20, but SKIP multiples of 3 (use continue).
# Write your code below ↓

for i in range(1, 20):
    if i % 3 == 0:
        continue
    print(i)

# ===== Big Exercise =====
# 1. Use a for loop with break to find the first multiple of 7
#    that is greater than 100. Print it.
# 2. Use a for loop with continue to print only the odd numbers from 1 to 50.
# Write your code below ↓

for i in range(100, 200):
    if i % 7 == 0:
        print(f"{i}")
        break

for i in range(1, 51):
    if i % 2 != 0:
        print(i)
    else:
        continue

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   total = 0
#   while True:
#       n = int(input("Enter a number (0 to stop): "))
#       if n == 0:
#           break
#       total += n
#   print(f"Sum: {total}")
# Practice 2:
#   for i in range(1, 21):
#       if i % 3 == 0:
#           continue
#       print(i)
# Big Exercise:
#   for i in range(101, 200):
#       if i % 7 == 0:
#           print(f"First multiple of 7 over 100: {i}")
#           break
#   for i in range(1, 51):
#       if i % 2 == 0:
#           continue
#       print(i)
