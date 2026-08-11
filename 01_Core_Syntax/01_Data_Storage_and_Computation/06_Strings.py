r'''
==================================================
第 06 课：字符串定义  |  Defining Strings
菜单对应：menu.md 第 14 课
==================================================

【本课说明】
字符串（文本）的多种定义写法。

【本课内容】
- 单引号与双引号、引号嵌套
- 三引号：多行文本
- 转义字符（常用）：
    \n  换行          \t  制表符（Tab）
    \\  反斜杠        \'  单引号       \"  双引号
    \r  回车          \b  退格
    \uXXXX  Unicode（如 \u4e2d → 中）

【如何使用本文件】
1. 运行本文件：uv run python 06_Strings.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 引号必须成对出现
- 需要换行：用三引号或 \n
- \n 是一个字符，不是两个
'''


# ===== Learn 1: Quotes =====
print('single quotes')
print("double quotes")
print('''three quotes''')

# Nested quotes: outer double, inner single (or vice versa)
print("He said: 'hi'")
print('She said: "hi"')

# ===== Practice 1 =====
# Print:  He asked: "Are you 'ok'?"  (one pair of outer quotes)
# Write your code below ↓

print("He asked: 'Are you 'ok'?'")

# ===== Learn 2: Triple quotes for multi-line =====
poem = """Line one
Line two"""
print(poem)

# ===== Practice 2 =====
# Store a 2-line song lyric with triple quotes and print it.
# Write your code below ↓

print("""Line one
Line two""")

# ===== Learn 3: Escape sequences =====
print('Line1\nLine2')            # backslash-n = new line
print('Column1\tColumn2')        # backslash-t = tab
print('A backslash: \\')         # backslash-backslash = one backslash
print('She said: "hi"')          # quotes inside double-quoted string
print('Tab:start\tend')         # \t = tab
print('Quote: \'hi\'')        # \' = single quote in single-quoted string
print('Back\\Slash')          # \\ = one backslash
print('Unicode: \u4e2d')         # \uXXXX = Unicode char (中)

# ===== Practice 3 =====
# Print a 3-line address using ONE print with backslash-n.
# Write your code below ↓

print('Line1\nLine2\nLine3')

# ===== Big Exercise =====
# Print this box (rows must line up):
#   +-------+
#   | HELLO |
#   +-------+
# Do it TWICE: once with triple quotes, once with backslash-n.
# Write your code below ↓

print("""+-------+
| HELLO |
+-------+""")

print('+-------+\n| HELLO |\n+-------+')
#===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print("He asked: \"Are you 'ok'?\"")
# Practice 2:
#   lyric = """Twinkle twinkle little star
# how I wonder what you are"""
#   print(lyric)
# Practice 3:
#   print('123 Main St\nApt 4B\nNew York')
# Big Exercise:
#   box = """+-------+
# | HELLO |
# +-------+ """
#   print(box)
#   print('+-------+
# | HELLO |
# +-------+')
