r'''
==================================================
第 01 课：面向对象基础：概述  |  OOP: Overview
菜单对应：menu.md 第 77 课
==================================================

【本课说明】
面向对象编程（Object-Oriented Programming，OOP）不是把所有代码都写进 class，而是把相关的数据和行为组织到对象中。

一个对象通常包含：
- 状态（state）：对象当前保存的数据
- 行为（behavior）：对象可以执行的操作
- 身份（identity）：它是内存中的一个独立对象

类（class）像一张设计图；实例（instance）是根据设计图创建出来的具体对象。本章会逐步学习如何定义类、保存状态和设计方法。

【本课内容】
- 对象、类、实例的关系
- 状态与行为
- 身份、类型和属性
- 什么时候使用 OOP
- 为什么要让对象负责自己的行为

【如何使用本文件】
1. 运行本文件：uv run python 01_OOP_Overview.py
2. 观察内置对象也有类型、属性和方法
3. 先用“对象负责什么”描述问题，再进入 class 语法
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 类不是对象本身，类是创建对象的模板
- 两个实例可以来自同一个类，但拥有不同的状态
- 不要为了使用 class 而使用 class；有清晰状态和行为边界时再建模
- 对象的方法通常应该操作自己的状态，而不是依赖大量全局变量
'''

# ===== Learn 1: everything is an object =====
text = "python"
numbers = [1, 2, 3]

print(type(text))
print(type(numbers))
print(text.upper())       # behavior supplied by the str object
numbers.append(4)         # behavior supplied by the list object
print(numbers)

# Every object has an identity during its lifetime.
text_alias = text
print(text is text_alias)  # two names refer to the same object

# ===== Practice 1 =====
# Create one string object and one dictionary object.
# Print their types and call one method on each object.
# Write your code below ↓

text_str = "Python"
dict_str = {"key": "value"}

print(type(text_str))
print(type(dict_str))
print(text_str.upper())
dict_str["key"] = "new value"
print(dict_str)

# ===== Learn 2: state and behavior =====
# A useful object model connects data with the operations that use that data.
# For a bank account, the balance is state; deposit and withdraw are behavior.
# For a text document, the text is state; word_count and save are behavior.

account_state = {"owner": "Alice", "balance": 100.0}
print(account_state["owner"])
print(account_state["balance"])

# A dictionary can store state, but it does not enforce which operations are
# valid. A class can make the state/behavior relationship explicit.

# ===== Practice 2 =====
# Choose a real-world object such as a playlist or a shopping cart.
# Write a comment listing two pieces of state and two behaviors it should own.
# Then create a dictionary containing the two state values and print it.
# Write your code below ↓

playlist_state = {"title": "Shan's Playlist", "tracks": ["I", "Love", "You"]}

print(playlist_state)

# ===== Learn 3: when a class helps =====
# Prefer a class when several values belong together and the same operations
# must be performed consistently for many independent instances.
# The next lessons turn this idea into class and instance syntax.

# ===== Big Exercise: design an object card =====
# Pick one domain object: Book, Temperature, Task, or another useful object.
# Write a comment-based design card containing:
#   1. The class name.
#   2. At least three pieces of state.
#   3. At least three behaviors.
#   4. One rule the object should protect, such as a non-negative price.
# Do not define the class yet; focus on the model before the syntax.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   text = "hello"
#   data = {"language": "Python"}
#   print(type(text))
#   print(type(data))
#   print(text.upper())
#   print(data.get("language"))
# Practice 2:
#   # Playlist state: name, songs
#   # Playlist behavior: add_song, remove_song
#   playlist = {"name": "Focus", "songs": ["Intro"]}
#   print(playlist)
# Big Exercise:
#   # Class: Task
#   # State: title, completed, priority
#   # Behavior: complete, reopen, summary
#   # Rule: a completed task cannot be completed twice
