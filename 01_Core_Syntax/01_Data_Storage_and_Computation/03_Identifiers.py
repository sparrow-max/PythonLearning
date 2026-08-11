"""
==================================================
第 03 课：标识符  |  Identifiers
菜单对应：menu.md 第 11 课
==================================================

【本课说明】
给变量（以及以后的函数、类）起名字的规则。

【本课内容】
- 四条命名规则：字母/数字/下划线、不能数字开头、不能是关键字、区分大小写

- 关键字：keyword.kwlist / keyword.iskeyword()
- Python 中的关键字包括：
    False、None、True、and、as、assert、async、await、break、class、continue、def、del、elif、else、except、
    finally、for、from、global、if、import、in、is、lambda、nonlocal、not、or、pass、raise、return、try、while、with 和 yield。

- 标识符:
    标识符是用于标识变量、函数、类等的名称。Python 中的标识符必须遵循以下规则：
    只能包含字母、数字和下划线，且不能以数字开头。
    不能使用关键字作为标识符。
    区分大小写。

- 命名惯例：变量使用小写字母+下划线（snake_case），常量用全大写字母+下划线，类名使用大驼峰（PascalCase），函数名使用小驼峰（camelCase）

【如何使用本文件】
1. 运行本文件：uv run python 03_Identifiers.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 1name、my-name、if 都是非法标识符
- class、for、if 等关键字不能用作变量名
"""

# ===== Learn 1: Valid vs invalid =====
student_name = "Alice"  # valid: letters + underscore
my_score = 90  # valid
_score = 1  # valid: may start with underscore
print(student_name, my_score, _score)

# 1name = 5      # invalid: starts with a digit
# my-name = 5    # invalid: "-" is not allowed
# if = 5         # invalid: "if" is a keyword

# ===== Practice 1 =====
# Which of these are valid identifiers?
# Define the valid ones and print them:
#   class    2score    user_name    user-name    Age    _temp
# Write your code below ↓


# ===== Learn 2: Keywords =====
import keyword

print(keyword.kwlist)  # all Python keywords
print(len(keyword.kwlist))  # how many there are

# ===== Practice 2 =====
# Use keyword.iskeyword() to check: "print", "True", "for"
# Write your code below ↓
print(keyword.iskeyword("print"))
print(keyword.iskeyword("True"))
print(keyword.iskeyword("for"))

# ===== Learn 3: Naming convention =====
# snake_case: lowercase words joined by underscores
#   total_price, student_name, is_valid
# Constants are often UPPER_CASE: MAX_SIZE = 100

# ===== Practice 3 =====
# Rename these bad names into good snake_case names and print them:
#   x = 5        (the price of a book)
#   y = "Alice"  (the name of a student)
# Write your code below ↓

book_piece = 5
student_name = "Alice"
print(book_piece, student_name)


# ===== Big Exercise =====
# Fix the 2 invalid identifiers below so the code runs:
#   my-var = 10
#   2nd_place = 20
#   total = my-var + 2nd_place
#   print(total)
# Write your code below ↓
my_var = 10
second_place = 20
total = my_var + second_place
print(total)

# ===== Reference Answers (try first, then compare) =====
# Practice 1: valid ones are user_name, Age, _temp
#   user_name = "Alice"
#   Age = 18
#   _temp = 36.5
#   print(user_name, Age, _temp)
# Practice 2:
#   print(keyword.iskeyword("print"))   # False
#   print(keyword.iskeyword("True"))    # True
#   print(keyword.iskeyword("for"))     # True
# Practice 3:
#   book_price = 5
#   student_name = "Alice"
#   print(book_price, student_name)
# Big Exercise:
#   my_var = 10
#   second_place = 20
#   total = my_var + second_place
#   print(total)              # 30
