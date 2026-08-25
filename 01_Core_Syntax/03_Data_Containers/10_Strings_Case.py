r'''
==================================================
第 10 课：字符串案例  |  Strings: Case Study
菜单对应：menu.md 第 45 课
==================================================

【本课说明】
综合使用字符串方法处理简单文本和格式化数据。

【本课内容】
- 解析分隔文本
- 统计词语
- 清理用户数据

【如何使用本文件】
1. 运行本文件：uv run python 10_Strings_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先清理再处理
- 明确分隔符是什么
- 大小写不同的字符串可能表示同一个词
'''

# ===== Learn 1: parse a simple record =====
# from itertools import product


record = "Alice|20|Beijing"
name, age_text, city = record.split("|")
age = int(age_text)
print(f"{name} is {age} and lives in {city}.")

# ===== Practice 1 =====
# Parse record = "Book,39.9,2" into product, price_text, quantity_text.
# Convert the numeric fields and print the total price.
# Write your code below ↓

record = "Book,39.9,2"

product, price_text, quantity_text = record.split(",")

price = float(price_text)

quantity = int(quantity_text)

total_price = price * quantity
print(f"{product}: {total_price:.2f}")


# ===== Learn 2: word statistics =====
sentence = "Python is simple and Python is powerful"
words = sentence.lower().split()
print(f"Word count: {len(words)}")
print(f"Python count: {words.count('python')}")

# ===== Practice 2 =====
# Given sentence = "red blue red green blue red":
# print the total word count and the count of "red".
# Write your code below ↓

sentence = "red blue red green blue red"

words = sentence.split()

print(f"Total word count: {len(words)}")
print(f"Red count: {words.count('red')}")

# ===== Big Exercise: log line parser =====
# Given log = "2025-08-11|INFO|User logged in":
#   1. Split it into date, level, and message.
#   2. Print a formatted line: [level] date: message
#   3. If level is "ERROR", print an extra warning line.
# Write your code below ↓

log = "2025-08-11|INFO|User logged in"

date, level, message =log.split("|")

print(f"[{level}] {date}: {message}")

if level == "ERROR":
    print("Warning: an error occurred")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   record = "Book,39.9,2"
#   product, price_text, quantity_text = record.split(",")
#   price = float(price_text)
#   quantity = int(quantity_text)
#   print(f"{product}: {price * quantity:.2f}")
# Practice 2:
#   sentence = "red blue red green blue red"
#   words = sentence.split()
#   print(len(words))
#   print(words.count("red"))
# Big Exercise:
#   log = "2025-08-11|INFO|User logged in"
#   date, level, message = log.split("|")
#   print(f"[{level}] {date}: {message}")
#   if level == "ERROR":
#       print("Warning: an error occurred")
