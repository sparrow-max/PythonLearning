r"""
==================================================
第 02 课：函数进阶：传参方式  |  Functions: Argument Passing
菜单对应：menu.md 第 64 课
==================================================

【本课说明】
本课回答一个常见问题：为什么函数修改参数后，有时外部变量变了，有时又没有变？

Python 不是简单的“按值传递”或“按引用传递”二选一。更准确的理解是：
1. 调用函数时，参数名会绑定到传入的同一个对象（object sharing）。
2. 参数名是函数内部的新名字，和外部变量名不是同一个名字。
3. `=` 是重新绑定名字；调用方法、索引赋值等可能是在原地修改对象。

| 操作类型 | 对象类型 | 是否影响外部变量 |
|---|---|---|
| 重新绑定（`=`） | 任意类型 | ❌ 不影响外部变量名 |
| 原地修改（方法、索引赋值等） | 可变类型（list、dict、set、自定义对象） | ✅ 影响同一个对象 |
| 原地修改 | 不可变类型（int、str、tuple） | ❌ 对象不能修改，通常会产生新对象并重新绑定 |

【本课内容】
- 参数名与对象的绑定关系
- 重新绑定与原地修改的区别
- 不可变对象：int、str、tuple
- 可变对象：list、dict、set、自定义对象
- `copy()`、浅拷贝与嵌套对象
- 如何设计“修改原对象”或“返回新对象”的函数

【如何使用本文件】
1. 运行本文件：uv run python 02_Argument_Passing.py
2. 先阅读每个 Learn 区的“发生了什么”，再运行代码验证
3. 在每个 Practice 中，先预测函数调用后外部变量的值
4. 在每个 Practice 的 Write your code below 下方写练习代码
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- Python 不会因为传参自动复制对象
- `parameter = ...` 只改变函数内部的参数名绑定
- `list.append()`、`dict[key] = value`、`set.add()` 会修改共享对象
- `list += [...]` 通常是原地扩展；`tuple += (...)` 会创建新元组
- `copy()` 是浅拷贝，只复制最外层；嵌套的可变对象仍可能共享
"""


# ===== Learn 1: rebinding an immutable value =====
# At the beginning of the call, the local name `number` and the outside
# name `value` refer to the same integer object.
def try_to_double(number):
    print(f"Inside before: {number}")
    number *= 2
    # int is immutable. `number *= 2` calculates a new int and rebinds
    # only the local name `number` to that new object.
    print(f"Inside after: {number}")


value = 10
try_to_double(value)
print(f"Outside: {value}")  # 10: the outside binding is unchanged

# ===== Practice 1 =====
# Before writing code, predict the two outputs: the inside value is uppercase,
# but the outside string should remain "python" because str is immutable.
# Define try_to_upper(text) that assigns text = text.upper() inside the function
# and prints it. Call it with "python", then print the original text outside.
# Write your code below ↓


def try_to_upper(text):
    text = text.upper()
    print(text)


original_text = "python"
try_to_upper(original_text)
print(original_text)  # "python": the outside string is unchanged


# ===== Learn 2: mutating a mutable value =====
# The parameter `tags` and the outside name `tags` refer to the same list.
def add_tag(tags):
    tags.append("python")  # changes the shared list object in place


tags = ["beginner"]
add_tag(tags)
print(tags)  # ["beginner", "python"]


# Rebinding the parameter is different from mutating the object.
def replace_list(items):
    items = ["new list"]  # only the local name changes
    print(f"Inside: {items}")


items = ["old list"]
replace_list(items)
print(items)  # ["old list"]


# The same rule applies to dictionaries and sets:
def activate_user(profile, permissions):
    profile["active"] = True  # dictionary mutation affects the caller
    permissions.add("read")  # set mutation affects the caller


profile = {"name": "Alice", "active": False}
permissions = {"write"}
activate_user(profile, permissions)
print(profile)
print(sorted(permissions))

# ===== Practice 2 =====
# Predict the list after the call: append() changes the shared list object.
# Define add_score(scores, score) that appends score to the given list.
# Call it with scores = [80, 90], then print scores outside the function.
# Write your code below ↓


def add_score(scores: list, score):
    scores.append(score)


scores = [80, 90]

add_score(scores, 100)

print(scores)


# ===== Learn 3: copy before changing =====
def add_default_tag(tags):
    new_tags = tags.copy()  # copy the outer list first
    new_tags.append("python")
    return new_tags


original = ["beginner"]
updated = add_default_tag(original)
print(original)  # ["beginner"]
print(updated)  # ["beginner", "python"]

# copy() is a shallow copy: only the outer container is copied.
outer = [["a"]]
outer_copy = outer.copy()
outer_copy[0].append("b")
print(outer)  # [["a", "b"]]: the inner list is shared

# If nested data must be completely independent, a deep copy is needed.
# The copy module and deepcopy() will be covered later.

# ===== Big Exercise: shopping cart update =====
# Given cart = ["Pen", "Book"]:
#   1. Define add_item(cart, item) that mutates the supplied cart.
#   2. Define with_gift_wrap(cart) that returns a copied cart with "Gift wrap"
#      added, leaving the original cart unchanged.
#   3. Demonstrate both behaviors with print statements.
#   4. Before running, predict the final contents of cart and wrapped_cart.
#   5. Explain in a comment which operation changed an existing object and
#      which operation created a new outer list.
# Write your code below ↓

cart = ["Pen", "Book"]


def add_item(cart: list, item):
    cart.append(item)


def with_gift_wrap(cart: list):
    cart_copy = cart.copy()  # create a new outer list
    cart_copy.append("Gift wrap")
    return cart_copy


add_item(cart, "Notebook")
wrapped = with_gift_wrap(cart)
print(cart)
print(wrapped)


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
