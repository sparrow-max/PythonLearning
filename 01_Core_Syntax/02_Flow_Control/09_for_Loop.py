r'''
==================================================
第 09 课：for 循环语法  |  for Loop Syntax
菜单对应：menu.md 第 30 课
==================================================

【本课说明】
遍历序列：对字符串、列表等每个元素执行一次。

【本课内容】
- for 遍历字符串
- for 遍历列表
- for 变量 in 序列

【如何使用本文件】
1. 运行本文件：uv run python 09_for_Loop.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- for 更适合遍历已知内容
- while 更适合不确定次数的循环
'''


# ===== Learn 1: for over a string =====
for ch in "Hello":
    print(ch)

# ===== Practice 1 =====
# Use a for loop to print each character of "Python" on its own line.
# Write your code below ↓

for c in "Python":
    print(c)


# ===== Learn 2: for over a list =====
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# ===== Practice 2 =====
# Given scores = [85, 92, 78, 60], use a for loop to print each score.
# Write your code below ↓

scores = [85, 92, 78, 60]

for score in scores:
    print(score)

# ===== Big Exercise =====
# Given a list of names, print a numbered greeting for each:
#   names = ["Alice", "Bob", "Charlie"]
#   1. Hello, Alice!
#   2. Hello, Bob!
#   3. Hello, Charlie!
# (hint: you can use a counter variable or enumerate)
# Write your code below ↓

names =["Alice", "Bob", "Charlie"]
i = 1
for name in names:
    print(f'{i}. Hello, {name}!')
    i += 1
# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   for ch in "Python":
#       print(ch)
# Practice 2:
#   scores = [85, 92, 78, 60]
#   for score in scores:
#       print(score)
# Big Exercise:
#   names = ["Alice", "Bob", "Charlie"]
#   i = 1
#   for name in names:
#       print(f"{i}. Hello, {name}!")
#       i += 1
