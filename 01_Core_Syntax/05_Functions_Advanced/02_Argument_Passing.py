r'''
==================================================
第 02 课：函数进阶：传参方式  |  Functions: Argument Passing
菜单对应：menu.md 第 64 课
==================================================

【本课说明】
理解函数参数传递的效果，区分重新绑定变量和修改可变对象。

【本课内容】
- 不可变对象传参
- 可变对象传参
- 重新绑定
- 原地修改
- copy 防止意外修改

【如何使用本文件】
1. 运行本文件：uv run python 02_Argument_Passing.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 函数内给参数重新赋值不会改变外部变量
- 函数内修改列表内容会影响外部列表
- 需要独立副本时使用 copy()
'''

# ===== Learn 1: rebinding an immutable value =====
def try_to_double(number):
    number *= 2             # rebinds the local parameter
    print(f"Inside: {number}")

value = 10
try_to_double(value)
print(f"Outside: {value}")    # 10: the outside integer is unchanged

# ===== Practice 1 =====
# Define try_to_upper(text) that assigns text = text.upper() inside the function
# and prints it. Call it with "python", then print the original text outside.
# Write your code below ↓


# ===== Learn 2: mutating a mutable value =====
def add_tag(tags):
    tags.append("python")    # changes the same list object

tags = ["beginner"]
add_tag(tags)
print(tags)                    # ["beginner", "python"]

# Rebinding the parameter is different from mutating the object.
def replace_list(items):
    items = ["new list"]      # only the local name changes

items = ["old list"]
replace_list(items)
print(items)                   # ["old list"]

# ===== Practice 2 =====
# Define add_score(scores, score) that appends score to the given list.
# Call it with scores = [80, 90], then print scores outside the function.
# Write your code below ↓


# ===== Learn 3: copy before changing =====
def add_default_tag(tags):
    new_tags = tags.copy()
    new_tags.append("python")
    return new_tags

original = ["beginner"]
updated = add_default_tag(original)
print(original)
print(updated)

# ===== Big Exercise: shopping cart update =====
# Given cart = ["Pen", "Book"]:
#   1. Define add_item(cart, item) that mutates the supplied cart.
#   2. Define with_gift_wrap(cart) that returns a copied cart with "Gift wrap"
#      added, leaving the original cart unchanged.
#   3. Demonstrate both behaviors with print statements.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def try_to_upper(text):
#       text = text.upper()
#       print(text)
#   text = "python"
#   try_to_upper(text)
#   print(text)
# Practice 2:
#   def add_score(scores, score):
#       scores.append(score)
#   scores = [80, 90]
#   add_score(scores, 95)
#   print(scores)
# Big Exercise:
#   def add_item(cart, item):
#       cart.append(item)
#   def with_gift_wrap(cart):
#       new_cart = cart.copy()
#       new_cart.append("Gift wrap")
#       return new_cart
#   cart = ["Pen", "Book"]
#   add_item(cart, "Notebook")
#   wrapped = with_gift_wrap(cart)
#   print(cart)
#   print(wrapped)
