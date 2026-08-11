"""
==================================================
第 09 课：输入与输出  |  Input and Output
菜单对应：menu.md 第 17 课
==================================================

【本课说明】
让程序与用户交互：屏幕输出与键盘输入。

【本课内容】
- print() 输出：逗号分隔、sep 与 end 参数
- input() 输入：返回值永远是字符串
- int() / float() 把字符串转成数字
- 四种类型转换：
    · int()   字符串/浮点 → 整数（截断，不四舍五入）
    · float() 字符串/整数 → 浮点数
    · str()   任意类型 → 字符串
    · bool()  0/空 → False，非零/非空 → True

【如何使用本文件】
1. 运行本文件：uv run python 09_Input_Output.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- input() 永远返回字符串！做运算前必须先转换
- 运行本文件时会暂停等待键盘输入
- int(“3.9”) 会报错，要先 float() 再 int()
- int(3.9) = 3（截断，不是四舍五入）
- bool(“False”) = True（非空字符串都是 True，内容不算）
"""

# ===== Learn 1: print =====
print("Hello", "Python", 3.14, True)  # comma = automatic space
print("A", "B", sep="-")  # sep changes the separator
print("A", end="")  # end="" removes the newline
print("B")
print("---")

# ===== Practice 1 =====
# Print 1, 2, 3 on one line WITHOUT spaces (use sep="").
# Write your code below ↓

print(1, 2, 3, sep="")

# ===== Learn 2: input always returns a string =====
name = input("Your name: ")
print(f"Hi, {name}!")
print(type(name))  # <class 'str'> always

# ===== Practice 2 =====
# Ask for the user's city and print "I live in ...".
# Write your code below ↓
city = input("Your city: ")
print(f"I live in {city}.")

# ===== Learn 3: Converting input =====
age = int(input("Your age: "))  # "18" -> 18
print(f"Next year you are {age + 1}")
price = float(input("Price: "))
print(f"Double price: {price * 2}")

# ===== Practice 3 =====
# Ask for two integers and print their sum.
# Write your code below ↓

a = int(input("First: "))
b = int(input("Second: "))
print(a + b)

# ===== Learn 4: Type conversion (int / float / str / bool) =====
# Convert between types using int(), float(), str(), bool()

# --- int() ---
print(int("42"))  # 42      str -> int
print(int(3.9))  # 3       float -> int (truncates toward zero, NOT rounds!)
print(int(-3.9))  # -3      also truncates toward zero
print(int(True))  # 1       bool -> int (True=1, False=0)

# --- float() ---
print(float("3.14"))  # 3.14    str -> float
print(float(5))  # 5.0     int -> float

# --- str() ---
print(str(42))  # "42"    int -> str
print(str(3.14))  # "3.14"  float -> str
print(str(True))  # "True"  bool -> str

# --- bool() ---
print(bool(0))  # False   zero is falsy
print(bool(42))  # True    non-zero is truthy
print(bool(""))  # False   empty string is falsy
print(bool("hi"))  # True    non-empty string is truthy
print(bool("False"))  # True (!) non-empty string, content doesn't matter

# --- Pitfall: int("3.9") crashes ---
# int("3.9")     # ValueError!
print(int(float("3.9")))  # 3  correct: float first, then int

# ===== Practice 4 =====
# x = "99", y = 3.7, z = 0, w = ""
# 1. Convert x to int, add 1, print -> 100
# 2. Convert y to int, print -> 3
# 3. Convert z to bool, print -> False
# 4. Convert w to bool, print -> False
# Write your code below ↓

x = "99"
y = 3.7
z = 0
w = ""
print(int(x)+1)
print(int(y))
print(bool(z))
print(bool(w))

# ===== Big Exercise: shopping receipt =====
# 1. input: goods name, unit price (float), quantity (int)
# 2. total = price * quantity
# 3. Print:
#    ----------
#    goods: ...
#    price: ... x ...
#    total: ...
#    ----------
# Write your code below ↓

goods = input("goods: ")
price = float(input("price: "))
quantity = int(input("quantity: "))
total = price * quantity
print("----------")
print(f"goods: {goods}")
print(f"price: {price} x {quantity}")
print(f"total: {total}")
print("----------")


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(1, 2, 3, sep="")
# Practice 2:
#   city = input("Your city: ")
#   print(f"I live in {city}")
# Practice 3:
#   a = int(input("First: "))
#   b = int(input("Second: "))
#   print(a + b)
# Practice 4:
#   x = "99"
#   y = 3.7
#   z = 0
#   w = ""
#   print(int(x) + 1)    # 100
#   print(int(y))        # 3
#   print(bool(z))       # False
#   print(bool(w))       # False
# Big Exercise:
#   goods = input("goods: ")
#   price = float(input("price: "))
#   quantity = int(input("quantity: "))
#   total = price * quantity
#   print("----------")
#   print(f"goods: {goods}")
#   print(f"price: {price} x {quantity}")
#   print(f"total: {total}")
#   print("----------")
