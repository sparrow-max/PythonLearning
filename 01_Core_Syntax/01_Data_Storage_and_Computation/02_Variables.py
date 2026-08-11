'''
==================================================
第 02 课：变量  |  Variables
菜单对应：menu.md 第 10 课
==================================================

【本课说明】
用名字存储数据：给数据起个名字，程序运行时随时记录和修改。

变量命名常用三种风格：
- 大驼峰（PascalCase）：每个单词首字母都大写，如 MyStudentName（Python 中用于类名）
- 小驼峰（camelCase）：首个单词小写、其余单词首字母大写，如 myStudentName
- 下划线（snake_case）：单词全小写、用下划线连接，如 my_student_name（Python 变量推荐用这种）
补充一点：Python 官方推荐用下划线 snake_case 给变量命名（PEP 8 规范）；大驼峰留给类名（第 8 课面向对象会用到）。具体的命名规则（不能数字开头、避开关键字等）在第 3 课「标识符」细讲。

【本课内容】
- 定义变量：name = value（= 是赋值，把右边值存进左边名字）
- 重新赋值：新值会覆盖旧值
- 用旧值更新：count = count + 1
- 多变量赋值：链式 a = b = c = 0、元组解包 a, b = 1, 2、星号解包 a, *b = 1, 2, 3

【如何使用本文件】
1. 运行本文件：uv run python 02_Variables.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 变量名要见名知意，如 student_name
- 同一变量可反复赋值，只保留最新值
- 变量之间可以互相赋值：b = a
'''


# ===== Learn 1: Defining variables =====
name = "Alice"          # str
age = 18                # int
height = 1.75           # float
print(name)
print(age)
print(height)

# ===== Practice 1 =====
# Define a variable for your favorite food and print it.
# Write your code below ↓
MyFavoriteFood = "fish and chips"
print(MyFavoriteFood)

# ===== Learn 2: Reassignment =====
age = 18
print(age)              # 18
age = 19                # new value replaces the old one
print(age)              # 19

# A variable can take the value of another variable
a = 5
b = a
print(b)                # 5

# ===== Practice 2 =====
# 1. Define score = 90 and print it.
# 2. Reassign score to 95 and print again.
# Write your code below ↓

score = 90
print(score)
score = 95
print(score)

# ===== Learn 3: Updating with the old value =====
count = 1
count = count + 1       # read old value, add 1, store back
print(count)            # 2

# ===== Practice 3 =====
# Define money = 100, then set money = money + 50, print the result.
# Write your code below ↓

money = 100
money = money + 50
print(money)            # 150

# ===== Learn 4: Multi-variable assignment =====
# 1) Chain assignment: several variables get the SAME value
a = b = c = 0
print(a, b, c)          # 0 0 0

# 2) Tuple unpacking: assign DIFFERENT values in one line
x, y, z = 1, 2, 3
print(x, y, z)          # 1 2 3

# 3) Unpack from a list
name, age = ["Alice", 18]
print(name, age)

# 4) Star unpacking: the remaining values become a list
# 星号解包：把多余的值收集成一个列表
first, *rest = 1, 2, 3, 4
print(first, rest)      # 1 [2, 3, 4]

# 星号解包的变形用法：
# - 星号在中间：把中间的值收集起来
a, *middle, z = 1, 2, 3, 4, 5
print(a, middle, z)     # 1 [2, 3, 4] 5

# - 星号在最前面：把前面的值收集起来
*head, last = 1, 2, 3, 4
print(head, last)       # [1, 2, 3] 4

# - 也可以从字符串解包
first_char, *rest_chars = "Python"
print(first_char, rest_chars)   # P ['y', 't', 'h', 'o', 'n']

# Pitfall: the number of names must match the number of values
# a, b = 1, 2, 3        # ValueError: too many values to unpack

# ===== Practice 4 =====
# 1. On one line, set p = q = r = 100, then print all three.
# 2. On one line, assign name = "Bob" and score = 90, then print both.
# Write your code below ↓

p = q = r = 100
print(p, q, r)

name, score = "Bob", 90
print(name, score)

# ===== Big Exercise =====
# Describe a student with variables: name, age, city.
# 1. Print all three.
# 2. The student has a birthday: age = age + 1, print age again.
# Write your code below ↓
name = "Alice"
age = 18
city = "London"
print(name)
print(age)
print(city)
age = age + 1
print(age)              # 19


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   food = "dumplings"
#   print(food)
# Practice 2:
#   score = 90
#   print(score)
#   score = 95
#   print(score)
# Practice 3:
#   money = 100
#   money = money + 50
#   print(money)        # 150
# Practice 4:
#   p = q = r = 100
#   print(p, q, r)        # 100 100 100
#   name, score = "Bob", 90
#   print(name, score)
# Big Exercise:
#   name = "Alice"
#   age = 18
#   city = "Beijing"
#   print(name)
#   print(age)
#   print(city)
#   age = age + 1
#   print(age)          # 19
