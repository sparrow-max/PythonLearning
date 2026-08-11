'''
==================================================
第 04 课：变量交换案例  |  Variable Swap
菜单对应：menu.md 第 12 课
==================================================

【本课说明】
经典案例：交换两个变量的值。

【本课内容】
- 方法一：用临时变量 temp 中转
- 方法二：Python 一行交换 a, b = b, a
同理可用 a,b,c,...n = n,...,c,b,a 来进行多值交换
- 错误示范：a = b; b = a 会丢失原值

【如何使用本文件】
1. 运行本文件：uv run python 04_Variable_Swap.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 交换必须先保存旧值，否则数据丢失
- 一行交换是 Python 特色写法，面试常考
'''


# ===== Learn 1: Swap with a temp variable =====
a = 10
b = 20
print("before:", a, b)         # 10 20

temp = a        # save a's value

a = b           # a takes b's value
b = temp        # b takes the saved value
print("after:", a, b)          # 20 10

# ===== Practice 1 =====
# x = "left", y = "right". Swap them with a temp variable, print both.
# Write your code below ↓

x = "left"
y = "right"
print("before:",x,y)
temp = x
x = y
y = temp
print("after:",x,y)

# ===== Learn 2: The Pythonic one-line swap =====
x = 1
y = 2
x, y = y, x                     # no temp variable needed
print(x, y)                     # 2 1

# ===== Practice 2 =====
# Swap apple = "red", banana = "yellow" using the one-line way.
# Write your code below ↓

apple = "red"
banana = "yellow"
apple, banana = banana, apple
print(apple,banana)
# ===== Learn 3: What NOT to do =====
# This does NOT swap:
a = 10
b = 20
a = b
b = a
print(a, b)                     # 20 20 — b's original value is lost!
# After "a = b", the old 10 is gone; "b = a" just copies 20 back.

# ===== Practice 3 =====
# Before running, predict the output of the code above.
# Run the file and check your prediction.
# Write your prediction here ↓
print(20,20)
# ===== Big Exercise =====
# Rotate three variables: a -> b -> c -> a
#   a = 1, b = 2, c = 3  becomes  a = 3, b = 1, c = 2
# Print before and after.
# Write your code below ↓
a, b, c =1, 2, 3
a, b, c =c, a, b
print(a,b,c)
# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   x = "left"
#   y = "right"
#   temp = x
#   x = y
#   y = temp
#   print(x, y)
# Practice 2:
#   apple, banana = "red", "yellow"
#   apple, banana = banana, apple
#   print(apple, banana)
# Practice 3: output is "20 20"
# Big Exercise:
#   a, b, c = 1, 2, 3
#   a, b, c = c, a, b
#   print(a, b, c)              # 3 1 2
