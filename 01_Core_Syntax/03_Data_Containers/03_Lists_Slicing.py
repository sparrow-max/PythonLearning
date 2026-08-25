r'''
==================================================
第 03 课：列表 list：切片  |  Lists: Slicing
菜单对应：menu.md 第 38 课
==================================================

【本课说明】
使用切片一次取得列表的一段数据，并学习步长和反转。

【本课内容】
- list[start:stop]
- list[start:stop:step]
- 省略边界
- 切片复制

【如何使用本文件】
1. 运行本文件：uv run python 03_Lists_Slicing.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- stop 不包含
- 切片不会越界报错，但普通索引会
- step 不能为 0
'''

# ===== Learn 1: basic slicing =====
numbers = [0, 1, 2, 3, 4, 5]
print(numbers[1:4])       # [1, 2, 3], stop 4 is excluded
print(numbers[:3])        # [0, 1, 2]
print(numbers[3:])        # [3, 4, 5]
print(numbers[:])         # a shallow copy

# ===== Practice 1 =====
# Given letters = ["a", "b", "c", "d", "e", "f"]:
#   1. Print ["b", "c", "d"].
#   2. Print the last three items.
#   3. Print a copy of the whole list.
# Write your code below ↓

letters = ["a", "b", "c", "d", "e", "f"]

print(letters[1: 4])

print(letters[3:])

copy_letters = letters[:]
print(copy_letters)


# ===== Learn 2: step and reverse =====
values = [0, 1, 2, 3, 4, 5, 6, 7]
print(values[::2])        # even indexes
print(values[1::2])       # odd indexes
print(values[1:7:2])      # start, stop, step
print(values[::-1])       # reverse copy
print(values[6:1:-2])     # reverse with a step

# ===== Practice 2 =====
# Given numbers = [1, 2, 3, 4, 5, 6, 7, 8]:
#   1. Print the odd-position values using a step.
#   2. Print the list in reverse order.
#   3. Print [3, 4, 5, 6].
# Write your code below ↓

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

print(numbers[1::2])

print(numbers[::-1])

print(numbers[2:6])

# ===== Learn 3: slice assignment =====
letters = ["a", "b", "c", "d"]
letters[1:3] = ["X", "Y", "Z"]
print(letters)             # the slice can change length

# ===== Big Exercise: page windows =====
# Given pages = list(range(1, 21)):
#   1. Print pages 1-5.
#   2. Print pages 6-10.
#   3. Print every second page.
#   4. Print all pages in reverse order.
# Use slicing for every result.
# Write your code below ↓

pages = list(range(1, 21))

print(pages[0:5])

print(pages[5:10])

print(pages[::2])

print(pages[::-1])

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   letters = ["a", "b", "c", "d", "e", "f"]
#   print(letters[1:4])
#   print(letters[-3:])
#   print(letters[:])
# Practice 2:
#   numbers = [1, 2, 3, 4, 5, 6, 7, 8]
#   print(numbers[::2])
#   print(numbers[::-1])
#   print(numbers[2:6])
# Practice 3 is the Learn 3 example:
#   letters[1:3] = ["X", "Y", "Z"]
# Big Exercise:
#   pages = list(range(1, 21))
#   print(pages[:5])
#   print(pages[5:10])
#   print(pages[::2])
#   print(pages[::-1])
