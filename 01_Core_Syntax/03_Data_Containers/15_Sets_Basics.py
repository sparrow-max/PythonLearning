r'''
==================================================
第 15 课：集合 set：基本操作  |  Sets: Basics
菜单对应：menu.md 第 50 课
==================================================

【本课说明】
集合保存不重复的元素，适合去重和快速成员判断。

【本课内容】
- 创建集合
- 去重
- add、remove、discard
- 集合无索引

【如何使用本文件】
1. 运行本文件：uv run python 15_Sets_Basics.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 空集合要写 set()，{} 是空字典
- 集合没有稳定的索引顺序
- remove 找不到元素会报错，discard 不会
'''

# ===== Learn 1: create and deduplicate =====
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)
print(sorted(numbers))
print(2 in numbers)

# A set from a list removes duplicates.
words = ["python", "sql", "python", "ai"]
unique_words = set(words)
print(sorted(unique_words))

# ===== Practice 1 =====
# Given visitors = ["Alice", "Bob", "Alice", "Charlie", "Bob"],
# create a set of unique visitors and print its sorted form and length.
# Write your code below ↓
visitors = ["Alice", "Bob", "Alice", "Charlie", "Bob"]

uni_visitors = set(visitors)
print(uni_visitors)
print(sorted(uni_visitors))
print(len(uni_visitors))

# ===== Learn 2: add and remove =====
tags = {"python", "beginner"}
tags.add("containers")
tags.discard("old")       # safe even when the value is absent
tags.remove("beginner")   # the value exists here
print(sorted(tags))

# ===== Practice 2 =====
# Start with colors = {"red", "blue"}.
# Add "green", discard "yellow", and print the sorted set.
# Write your code below ↓

colors = {"red", "blue"}

colors.add("green")
colors.discard("yellow")
print(sorted(colors))

# ===== Big Exercise: unique word counter =====
# Given words = ["red", "blue", "red", "green", "blue", "red"]:
#   1. Print the unique words in sorted order.
#   2. Print how many unique words there are.
#   3. Check whether "green" and "yellow" are present.
# Write your code below ↓

words = ["red", "blue", "red", "green", "blue", "red"]

unique_words = set(words)
print(sorted(unique_words))
print(len(unique_words))
print("green" in unique_words)
print("yellow" in unique_words)

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   visitors = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
#   unique_visitors = set(visitors)
#   print(sorted(unique_visitors), len(unique_visitors))
# Practice 2:
#   colors = {"red", "blue"}
#   colors.add("green")
#   colors.discard("yellow")
#   print(sorted(colors))
# Big Exercise:
#   words = ["red", "blue", "red", "green", "blue", "red"]
#   unique = set(words)
#   print(sorted(unique))
#   print(len(unique))
#   print("green" in unique)
#   print("yellow" in unique)
