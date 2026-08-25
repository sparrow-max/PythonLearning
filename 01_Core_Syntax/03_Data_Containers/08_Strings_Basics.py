r'''
==================================================
第 08 课：字符串 str：基本操作  |  Strings: Basic Operations
菜单对应：menu.md 第 43 课
==================================================

【本课说明】
字符串也是一种有序、不可变的字符序列。

【本课内容】
- 索引与切片
- 字符串长度
- 成员判断
- 不可变性

【如何使用本文件】
1. 运行本文件：uv run python 08_Strings_Basics.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 字符串索引同样从 0 开始
- 字符串不能通过索引直接修改
- 切片会产生新的字符串
'''

# ===== Learn 1: strings are sequences =====
text = "Python"
print(text[0])          # P
print(text[-1])         # n
print(text[1:4])        # yth
print(len(text))
print("Py" in text)

# ===== Practice 1 =====
# Given word = "container":
#   1. Print the first and last characters.
#   2. Print the middle slice "ntain".
#   3. Print the word in reverse order.
# Write your code below ↓

word = "container"

print(word[0],word[-1])

print(word[2:7])

print(word[::-1])

# ===== Learn 2: strings are immutable =====
name = "Alice"
# name[0] = "M"         # TypeError: strings cannot change in place
name = "M" + name[1:]    # create a new string instead
print(name)

message = "Hello" + ", " + "Python!"
print(message)

# ===== Practice 2 =====
# Given first = "Data" and second = "Science":
#   1. Combine them with a space.
#   2. Print the combined string's length.
#   3. Print whether "Sci" appears in it.
# Write your code below ↓

first, second = "Data", "Science"

Combined = first + " " + second
print(Combined)
print(len(Combined))
print("Sci" in Combined)

# ===== Big Exercise: text inspector =====
# Given text = "Python makes data useful":
#   1. Print the first five characters.
#   2. Print the last six characters.
#   3. Print the reversed text.
#   4. Print its length.
#   5. Print whether "data" appears in the text.
# Write your code below ↓

text = "Python makes data useful"

print(text[:5])
print(text[-6:])
print(text[::-1])
print(len(text))
print("data" in text)


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   word = "container"
#   print(word[0], word[-1])
#   print(word[2:7])
#   print(word[::-1])
# Practice 2:
#   first = "Data"
#   second = "Science"
#   combined = first + " " + second
#   print(combined)
#   print(len(combined))
#   print("Sci" in combined)
# Big Exercise:
#   text = "Python makes data useful"
#   print(text[:5])
#   print(text[-6:])
#   print(text[::-1])
#   print(len(text))
#   print("data" in text)
