r'''
==================================================
第 09 课：字符串 str：常用方法  |  Strings: Common Methods
菜单对应：menu.md 第 44 课
==================================================

【本课说明】
学习字符串清理、查找、拆分、连接和替换。

【本课内容】
- strip、lower、upper
- split、join
- replace、find、count
- startswith、endswith

【如何使用本文件】
1. 运行本文件：uv run python 09_Strings_Methods.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 字符串方法通常返回新字符串
- split 返回列表，join 连接字符串
- find 找不到时返回 -1
'''

# ===== Learn 1: clean and change case =====
raw = "  Python Learning  "
clean = raw.strip()
print(clean)
print(clean.lower())
print(clean.upper())
print(clean.startswith("Python"))
print(clean.endswith("ing"))

# ===== Practice 1 =====
# Given text = "  Hello, World!  ":
# strip it, print lowercase, uppercase, and whether it starts with "Hello".
# Write your code below ↓

text = "  Hello, World!  "

clean_text = text.strip()

print(text)

print(clean_text)

print(clean_text.lower())

print(clean_text.upper())

print(clean_text.startswith("Hello"))

# ===== Learn 2: split and join =====
line = "apple,banana,cherry"
parts = line.split(",")
print(parts)
print(" | ".join(parts))

sentence = "Python is easy to learn"
words = sentence.split()
print(words)
print("_".join(words))

# ===== Practice 2 =====
# Given csv = "2025-08-11,Python,Beginner":
# split it into fields, then join the fields with " / ".
# Write your code below ↓

csv = "2025-08-11,Python,Beginner"

csv_parts = csv.split(",")

print(csv_parts)
print(" / ".join(csv_parts))


# ===== Learn 3: search and replace =====
text = "I like Java. Java is popular."
print(text.count("Java"))
print(text.find("popular"))
print(text.replace("Java", "Python"))

# ===== Big Exercise: normalize a sentence =====
# Given raw = "  Python, python, PYTHON  ":
#   1. Strip the outside spaces and convert to lowercase.
#   2. Split by comma.
#   3. Strip each part.
#   4. Remove duplicates while keeping the result as a list.
#   5. Join the final values with " | ".
# (Hint: use a loop for the cleaning step; sets are taught later.)
# Write your code below ↓

raw = "  Python, python, PYTHON  "

parts = raw.lower().split(",")

clean = []

for part in parts:
    part = part.strip()
    if part not in clean:
        clean.append(part)

print("|".join(clean))

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   text = "  Hello, World!  "
#   text = text.strip()
#   print(text.lower())
#   print(text.upper())
#   print(text.startswith("Hello"))
# Practice 2:
#   csv = "2025-08-11,Python,Beginner"
#   fields = csv.split(",")
#   print(" / ".join(fields))
# Big Exercise:
#   raw = "  Python, python, PYTHON  "
#   parts = raw.strip().lower().split(",")
#   cleaned = []
#   for part in parts:
#       part = part.strip()
#       if part not in cleaned:
#           cleaned.append(part)
#   print(" | ".join(cleaned))
