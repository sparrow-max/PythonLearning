'''
==================================================
第 01 课：字面量  |  Literals
菜单对应：menu.md 第 09 课
==================================================

【本课说明】
Python 最基础的概念：直接写在代码里的固定值，不依赖任何变量。

【本课内容】
- 五类基本字面量：整数 int、浮点数 float、字符串 str、布尔值 bool、空值 None
- 数据容器（列表 / 元组 / 字典 / 集合）—— 详见第 3 章
- 字符串的三种写法：单引号、双引号、三引号（多行文本）

【字面量类型及书写格式】
- 整数 int：42、-7、0
- 浮点数 float：3.14、-0.5、2.0
- 字符串 str："Hello"、'Python'、"""可换行的多行文本"""
- 布尔值 bool：True、False（注意首字母大写）
- 空值：None
- 数据容器（详见第 3 章）：
    · 列表 list：[1, 2, 3]
    · 元组 tuple：(1, 2, 3)
    · 字典 dict：{"name": "Alice"}
    · 集合 set：{1, 2, 3}

【如何使用本文件】
1. 运行本文件：uv run python 01_Literals.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 字符串必须加引号，引号必须成对
- 引号嵌套时，外层与内层要用不同引号
- “123”带引号是字符串，123 是数字
'''


# ===== Learn 1: Basic literals =====
print(42)              # int
print(3.14)            # float
print("Hello")         # str
print(True)            # bool
print(None)            # NoneType
print([1, 2, 3])       # list

# ===== Practice 1 =====
# Print 4 literals of different types (int, float, str, bool).
# Write your code below ↓
print(1,3.2,"where",False)

# ===== Learn 2: String literals =====
# Strings need quotes: single or double, always in matched pairs
print('single quotes')
print("double quotes")

# Nested quotes: outer double + inner single (or vice versa)
print("He said: 'hi'")
print('She said: "bye"')

# ===== Practice 2 =====
# Print a sentence that contains BOTH ' and " inside quotes.
# Write your code below ↓

print("It said: 'meo'")
# ===== Learn 3: Multi-line string literals =====
# Triple quotes keep line breaks
poem = """Roses are red,
violets are blue."""
print(poem)

# ===== Practice 3 =====
# Print a 3-line poem using triple quotes.
# Write your code below ↓
print('''
Let's say 'Hello'
''')

# ===== Big Exercise =====
# Print a "name card" using only literals (no variables yet):
#   Name: Alice
#   Age: 18
#   City: Beijing
# Write your code below ↓

print("Name:Alice")
print("Age:18")
print("City:Beijing")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(2024)
#   print(9.8)
#   print("Python")
#   print(False)
# Practice 2:
#   print("He said: 'hi' and she said: \"bye\"")
# Practice 3:
#   print("""One two three,
# four five six,
# seven eight nine.""")
# Big Exercise:
#   print("Name: Alice")
#   print("Age: 18")
#   print("City: Beijing")
