r"""
==================================================
第 06 课：函数基础：综合案例  |  Functions: Case Study
菜单对应：menu.md 第 62 课
==================================================

【本课说明】
把函数、参数、返回值和容器结合起来，完成一个可拆分、可测试的小项目。

【本课内容】
- 函数拆分任务
- 列表与函数
- 字典记录与函数
- 用断言进行简单测试

【如何使用本文件】
1. 运行本文件：uv run python 06_Function_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先明确每个函数的输入和输出
- 不要让一个函数承担所有工作
- 返回数据比在函数内部直接打印更容易复用
"""


# ===== Learn 1: split a report into helpers =====
def mean_score(scores):
    return sum(scores) / len(scores)


def status_for(score):
    return "Pass" if score >= 60 else "Fail"


def student_report(name, scores):
    average_score = mean_score(scores)
    status = status_for(average_score)
    return f"{name}: {average_score:.1f} - {status}"


print(student_report("Alice", [92, 88, 95]))
print(student_report("Bob", [55, 68, 60]))

# ===== Practice 1 =====
# Define:
#   total(numbers): return the sum of a list
#   average(numbers): return the average using total(numbers)
# Print the average of [80, 90, 70].
# Write your code below ↓

def total(numbers:list)->float:
    return sum(numbers)

def average(numbers:list)->float:
    return total(numbers) / len(numbers)

numbers = [80, 90, 70]

print(average(numbers))

# ===== Learn 2: process a list with a function =====
def count_passed(scores):
    count = 0
    for score in scores:
        if score >= 60:
            count += 1
    return count


scores = [55, 72, 88, 59, 91]
print(f"Passed: {count_passed(scores)}")

# ===== Practice 2 =====
# Define format_prices(prices) that returns a list of strings,
# each formatted with two decimal places.
# Call it with [2, 3.5, 10.0] and print the returned list.
# Write your code below ↓

def format_prices(prices:list)-> list:
    result = []
    for n in prices:
        formatted = f"{n:.2f}"
        result.append(formatted)
    return result

str_list = format_prices([2, 3.5, 10.0])
print(str_list)

# ===== Learn 3: simple function checks =====
def discount_price(price, rate):
    return price * (1 - rate)


assert discount_price(100, 0.2) == 80
assert discount_price(50, 0) == 50
print("Discount tests passed")

# ===== Big Exercise: shopping report =====
# Given items = [
#   {"name": "Pen", "price": 2.5, "quantity": 4},
#   {"name": "Book", "price": 20.0, "quantity": 2},
# ]
# Define:
#   1. item_total(item): return price * quantity.
#   2. cart_total(items): return the sum of all item totals.
#   3. format_item(item): return "Pen x 4 = 10.00" style text.
# Print every formatted item and the cart total.
# Add at least two assert checks for item_total or cart_total.
# Write your code below ↓

def item_total(item:dict):
    return item["price"] * item["quantity"]

def cart_total(items:list):
    total = 0
    for item in items:
        total += item_total(item)
    return total

def format_item(item:dict):
    name = item["name"].strip().capitalize()
    return f'{name} x {item["quantity"]} = {item_total(item):.2f}'

items = [
  {"name": "Pen", "price": 2.5, "quantity": 4},
  {"name": "Book", "price": 20.0, "quantity": 2},
]

for item in items:
    print(format_item(item))

print(f"Cart total: {cart_total(items):.2f}")

assert cart_total(items) == 50.0
assert item_total(items[0]) == 10.0

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def total(numbers):
#       return sum(numbers)
#   def average(numbers):
#       return total(numbers) / len(numbers)
#   print(average([80, 90, 70]))
# Practice 2:
#   def format_prices(prices):
#       result = []
#       for price in prices:
#           result.append(f"{price:.2f}")
#       return result
#   print(format_prices([2, 3.5, 10.0]))
# Big Exercise:
#   items = [
#       {"name": "Pen", "price": 2.5, "quantity": 4},
#       {"name": "Book", "price": 20.0, "quantity": 2},
#   ]
#   def item_total(item):
#       return item["price"] * item["quantity"]
#   def cart_total(items):
#       total = 0
#       for item in items:
#           total += item_total(item)
#       return total
#   def format_item(item):
#       return f"{item['name']} x {item['quantity']} = {item_total(item):.2f}"
#   for item in items:
#       print(format_item(item))
#   print(f"Cart total: {cart_total(items):.2f}")
#   assert item_total(items[0]) == 10.0
#   assert cart_total(items) == 50.0
