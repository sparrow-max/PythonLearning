r'''
==================================================
第 11 课：元组 tuple：基本操作  |  Tuples: Basics
菜单对应：menu.md 第 46 课
==================================================

【本课说明】
元组是有序、不可变的数据容器，适合保存固定的一组值。

【本课内容】
- 创建元组
- 索引与切片
- 一个元素的元组
- 不可变性

【如何使用本文件】
1. 运行本文件：uv run python 11_Tuples_Basics.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 单元素元组必须有逗号
- 元组不能修改元素
- 括号有时可以省略，但逗号不能省略
'''

# ===== Learn 1: create and access tuples =====
point = (10, 20)
print(point[0])
print(point[-1])
print(point[0:1])
print(len(point))

# Parentheses can be omitted when commas make the tuple clear.
colors = "red", "green", "blue"
print(colors, type(colors))

# ===== Practice 1 =====
# Create dimensions = (1920, 1080).
# Print its width, height, length, and whether 1920 is inside it.
# Write your code below ↓

dimensions = 1920, 1080

print(f"Width: {dimensions[0]}, Height: {dimensions[1]}")
print(f"Length: {len(dimensions)}, 1920 is {'inside' if 1920 in dimensions else 'outside'}")


# ===== Learn 2: one-item tuples and immutability =====
one_item = (42,)
not_a_tuple = (42)
print(type(one_item))
print(type(not_a_tuple))

user = ("Alice", 20)
# user[1] = 21              # TypeError
user = ("Alice", 21)       # create a new tuple instead
print(user)

# ===== Practice 2 =====
# Create single = ("Python",) and prove that it is a tuple.
# Then create pair = ("Python", "SQL") and print its second item.
# Write your code below ↓

single = ("Python",)

print(type(single))

pair = ("Python", "SQL")
print(pair[1])

# ===== Big Exercise: coordinate =====
# Use a tuple to represent a 3D point (x, y, z).
# Print each coordinate, the length, and a sliced tuple containing y and z.
# Try to change x, observe the error, then leave that line commented out.
# Write your code below ↓

tuple = (10, 20, 30)

for coordinate in tuple:
    print(coordinate)

print(len(tuple))

print(tuple[1:])

# tuple[0] = 40              # TypeError


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   dimensions = (1920, 1080)
#   print(dimensions[0], dimensions[1])
#   print(len(dimensions))
#   print(1920 in dimensions)
# Practice 2:
#   single = ("Python",)
#   pair = ("Python", "SQL")
#   print(type(single))
#   print(pair[1])
# Big Exercise:
#   point = (3, 4, 5)
#   print(point[0], point[1], point[2])
#   print(len(point))
#   print(point[1:])
#   # point[0] = 99
