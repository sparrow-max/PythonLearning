r'''
==================================================
第 01 课：数据容器概述  |  Data Containers Overview
菜单对应：menu.md 第 36 课
==================================================

【本课说明】
认识 Python 中保存多个数据的四种主要容器。

【本课内容】
- list、tuple、set、dict 的特点
- 可变与不可变
- 按场景选择合适的容器
list : 有序、可变、允许重复
tuple : 有序、不可变、允许重复
set : 无序、可变、不允许重复
dict : 键值对、可变、键不可变

【如何使用本文件】
1. 运行本文件：uv run python 01_Containers_Overview.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 容器本身和容器里的元素是两个概念
- set 无序且不允许重复
- dict 通过 key 访问 value
'''

# ===== Learn 1: four common containers =====
fruits = ["apple", "banana", "apple"]          # list: ordered, mutable, duplicates allowed
point = (10, 20)                                  # tuple: ordered, immutable
raw_colors = ["red", "blue", "red"]
colors = set(raw_colors)                             # duplicates are removed
user = {"name": "Alice", "age": 20}             # dict: key -> value

print(fruits)
print(point)
print(sorted(colors))      # sort only for stable display
print(user["name"])

# ===== Practice 1 =====
# Create one example of each container:
#   1. A list of three favorite foods
#   2. A tuple containing a latitude and longitude
#   3. A set containing repeated numbers
#   4. A dictionary containing a book title and its price
# Print all four values and their types.
# Write your code below ↓

foods = ["apple", "chips and fish", "beaf"]

location = (10, 20)

num_set = {1, 2, 1}

book = {"title": "Python for Beginners", "price": 29.99}

print(foods)
print(location)
print(num_set)
print(book)

# ===== Learn 2: mutable versus immutable =====
numbers = [1, 2, 3]
numbers.append(4)              # a list can change in place
print(numbers)

point = (10, 20)
# point[0] = 99                 # TypeError: a tuple cannot change in place

profile = {"name": "Alice", "age": 20}
profile["age"] = 21             # a dictionary can change a value
profile["city"] = "Beijing"     # and add a new key
print(profile)

# ===== Practice 2 =====
# Decide which container is most suitable, then create it:
#   1. A shopping list that changes during the day
#   2. The RGB color of one pixel (three fixed numbers)
#   3. A collection of unique website tags
#   4. A person's name, age, and email
# Write your code below ↓

print('''
1. dict
2. tuple
3. set
4. list
    ''')


# ===== Big Exercise: container organizer =====
# Build these four values for a small class:
#   names: an ordered list of student names
#   classroom: a tuple containing building and room number
#   subjects: a set of unique subjects
#   scores: a dictionary mapping each name to a score
# Print each container and explain in a comment why its type fits.
# Write your code below ↓

names = ["Alice", "Bob", "Charlie"]

classroom = ("A", 301)

subjects = {"Python", "Math", "English"}

scores = {"Alice": 92, "Bob": 85, "Charlie": 88}

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   foods = ["rice", "noodles", "salad"]
#   location = (39.9, 116.4)
#   numbers = {1, 2, 2, 3}
#   book = {"title": "Python Basics", "price": 39.9}
#   print(foods, type(foods))
#   print(location, type(location))
#   print(numbers, type(numbers))
#   print(book, type(book))
# Practice 2:
#   shopping = ["milk", "bread"]
#   rgb = (255, 128, 0)
#   tags = {"python", "beginner"}
#   person = {"name": "Alice", "age": 20, "email": "a@example.com"}
# Big Exercise:
#   names = ["Alice", "Bob", "Charlie"]
#   classroom = ("A", 301)
#   subjects = {"Python", "Math", "English"}
#   scores = {"Alice": 92, "Bob": 85, "Charlie": 88}
#   print(names)
#   print(classroom)
#   print(sorted(subjects))
#   print(scores)
