'''
==================================================
第 07 课：字符串拼接  |  String Concatenation
菜单对应：menu.md 第 15 课
==================================================

【本课说明】
把多个字符串拼成一个字符串。

【本课内容】
- + 拼接：拼接后得到一个新字符串
- * 重复：把字符串重复 N 遍
- str() 把数字转成字符串再拼接

【如何使用本文件】
1. 运行本文件：uv run python 07_String_Concatenation.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 字符串 + 数字会报 TypeError
- 先 str(数字) 再拼接
'''


# ===== Learn 1: Concatenation with + =====
first = "Hello"
last = "World"
print(first + " " + last)       # Hello World

greeting = "Hi " + "there!"
print(greeting)


# ===== Practice 1 =====
# first_name = "Li", last_name = "Ming". Join into "Li Ming" and print.
# Write your code below ↓

first_name = "Li"
last_name = "Ming"

full_name = "Li"" ""Ming"
print(full_name)
print(first_name + " " + last_name)

# ===== Learn 2: Repetition with * =====
print("ha" * 3)                 # hahaha
print("-" * 20)                 # 20 dashes

# ===== Practice 2 =====
# 1. Print a line of 30 "=" signs.
# 2. Print "=" repeated 5 times followed by "!".
# Write your code below ↓

print("=" * 30)
print("=" * 5 + "!")

# ===== Learn 3: str + number fails =====
# print("age: " + 18)     # TypeError! str + int is not allowed
print("age: " + str(18))        # age: 18

# ===== Practice 3 =====
# Print "score: 95" by concatenating "score: " with the number 95.
# Write your code below ↓

print("score: " + str(95))

# ===== Big Exercise =====
# Build a sentence from parts and repeat it:
#   who = "Alice", verb = "loves", what = "Python"
# Print "Alice loves Python! " (with trailing space) repeated 3 times.
# Write your code below ↓

who = "Alice"
verb = "loves"
what = "Python"
sentence = who + " " + verb + " " + what + "! "
print(sentence * 3)


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   first_name = "Li"
#   last_name = "Ming"
#   print(first_name + " " + last_name)
# Practice 2:
#   print("=" * 30)
#   print("=" * 5 + "!")
# Practice 3:
#   print("score: " + str(95))
# Big Exercise:
#   who = "Alice"
#   verb = "loves"
#   what = "Python"
#   sentence = who + " " + verb + " " + what + "! "
#   print(sentence * 3)
