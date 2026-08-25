r'''
==================================================
第 04 课：列表 list：常用方法  |  Lists: Common Methods
菜单对应：menu.md 第 39 课
==================================================

【本课说明】
系统学习列表增删改查、排序和复制相关的方法。

【本课内容】
- append、extend、insert
- remove、pop、clear
- sort、reverse、copy
- 返回值与原列表变化

【如何使用本文件】
1. 运行本文件：uv run python 04_Lists_Methods.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- append 添加一个整体，extend 添加多个元素
- remove 按值删除，pop 按索引删除并返回
- sort() 原地修改并返回 None
'''

# ===== Learn 1: add and remove =====
items = ["a", "b"]
items.append("c")                  # add one item
items.extend(["d", "e"])            # add items from another iterable
items.insert(1, "X")                 # insert at an index
print(items)

items.remove("X")                   # remove the first matching value
last = items.pop()                   # remove and return the last item
first = items.pop(0)                 # remove and return index 0
print(items, last, first)

# ===== Practice 1 =====
# Start with numbers = [1, 2, 3].
# Use extend to add [4, 5], insert 0 at the beginning,
# remove 3, and pop the last value. Print the list and popped value.
# Write your code below ↓

numbers = [1, 2, 3]

numbers.extend([4, 5])

numbers.insert(0, 0)

numbers.remove(3)

poped = numbers.pop()

print(numbers, poped)

# ===== Learn 2: sort, reverse, and copy =====
scores = [72, 95, 68, 88]
ordered = sorted(scores)             # returns a new list
scores.sort(reverse=True)             # changes the original list
print(ordered)
print(scores)

copy_of_scores = scores.copy()
copy_of_scores.append(100)
print(scores)                         # unchanged
print(copy_of_scores)

# Be careful: mutating methods usually return None.
result = scores.sort()
print(result)                         # None

# ===== Practice 2 =====
# Given words = ["banana", "apple", "cherry"],
#   1. Create a new alphabetically sorted list.
#   2. Sort the original list in reverse order.
#   3. Print both lists.
# Write your code below ↓

words = ["banana", "apple", "cherry"]

sorted_words = sorted(words)

words.sort(reverse=True)

print(f"sorted_words: {sorted_words}, words: {words}")

# ===== Big Exercise: score manager =====
# Given scores = [88, 72, 95, 60, 88]:
#   1. Add score 100.
#   2. Remove the first score equal to 60.
#   3. Sort scores from high to low.
#   4. Print the highest score, lowest score, and final list.
#   5. Make a copy, append 0 to the copy, and prove the original is unchanged.
# Write your code below ↓

scores = [88, 72, 95, 60, 88]

scores.append(100)

scores.remove(60)

scores.sort(reverse=True)

print(f"Highest:{scores[0]}, Lowest:{scores[-1]}, Scores:{scores}")

copy_scores = scores.copy()
copy_scores.append(0)
print(f"copy_scores: {copy_scores}, scores: {scores}")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   numbers = [1, 2, 3]
#   numbers.extend([4, 5])
#   numbers.insert(0, 0)
#   numbers.remove(3)
#   popped = numbers.pop()
#   print(numbers, popped)
# Practice 2:
#   words = ["banana", "apple", "cherry"]
#   ordered = sorted(words)
#   words.sort(reverse=True)
#   print(ordered)
#   print(words)
# Big Exercise:
#   scores = [88, 72, 95, 60, 88]
#   scores.append(100)
#   scores.remove(60)
#   scores.sort(reverse=True)
#   print(scores[0], scores[-1], scores)
#   copy_scores = scores.copy()
#   copy_scores.append(0)
#   print(scores)
#   print(copy_scores)
