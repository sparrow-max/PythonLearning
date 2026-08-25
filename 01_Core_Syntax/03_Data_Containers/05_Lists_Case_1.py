r'''
==================================================
第 05 课：列表案例一  |  Lists: Case Study 1
菜单对应：menu.md 第 40 课
==================================================

【本课说明】
综合使用列表完成购物车和成绩统计等实际任务。

【本课内容】
- 列表中的数值统计
- 购物车总价
- 遍历列表处理每个元素

【如何使用本文件】
1. 运行本文件：uv run python 05_Lists_Case_1.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- sum、max、min 作用于数值列表
- 总价通常是单价乘数量
- 先确认列表为空时的情况
'''

# ===== Learn 1: score statistics =====
scores = [88, 92, 76, 90, 85]
total = sum(scores)
average = total / len(scores)
print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")

# ===== Practice 1 =====
# Given temperatures = [18.5, 21.0, 19.5, 25.0, 23.5]:
# print the total, average (one decimal place), highest, and lowest.
# Write your code below ↓

tempratures = [18.5, 21.0, 19.5, 25.0, 23.5]

total = sum(tempratures)

average = total/len(tempratures)

print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")

# ===== Learn 2: shopping cart totals =====
cart = [
    {"name": "Notebook", "price": 12.5, "quantity": 2},
    {"name": "Pen", "price": 2.0, "quantity": 5},
]

total = 0
for item in cart:
    subtotal = item["price"] * item["quantity"]
    total += subtotal
    print(f"{item['name']}: {subtotal:.2f}")
print(f"Cart total: {total:.2f}")

# ===== Practice 2 =====
# Given prices = [19.9, 5.5, 12.0, 8.6],
# calculate the total, then print the total after a 10% discount.
# Write your code below ↓

prices = [19.9, 5.5, 12.0, 8.6]

total = sum(prices)
discount = total * 0.1
print(f"Total: {total:.2f}, Discount: {discount:.2f}, Final Total: {total - discount:.2f}")

# ===== Big Exercise: class score report =====
# Given a list of student records:
#   students = [
#       {"name": "Alice", "score": 92},
#       {"name": "Bob", "score": 68},
#       {"name": "Charlie", "score": 85},
#   ]
# Print each student's name and pass/fail status (60 is passing).
# Then print the class average.
# Write your code below ↓

students = [
    {"name": "Alice", "score": 92},
    {"name": "Bob", "score": 68},
    {"name": "Charlie", "score": 85},
]

total = 0

for student in students:
    if student["score"] >= 60:
        result = "Pass"
    else:
        result = "Fail"

    total += student["score"]

    print(f'Student name:{student["name"]}, Result: {result}')

average_score = total / len(students)
print(f"Class average: {average_score:.1f}")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   temperatures = [18.5, 21.0, 19.5, 25.0, 23.5]
#   print(sum(temperatures))
#   print(f"{sum(temperatures) / len(temperatures):.1f}")
#   print(max(temperatures))
#   print(min(temperatures))
# Practice 2:
#   prices = [19.9, 5.5, 12.0, 8.6]
#   total = sum(prices)
#   print(f"{total:.2f}")
#   print(f"{total * 0.9:.2f}")
# Big Exercise:
#   students = [
#       {"name": "Alice", "score": 92},
#       {"name": "Bob", "score": 68},
#       {"name": "Charlie", "score": 85},
#   ]
#   for student in students:
#       result = "Pass" if student["score"] >= 60 else "Fail"
#       print(student["name"], result)
#   average = sum(student["score"] for student in students) / len(students)
#   print(f"Class average: {average:.1f}")
