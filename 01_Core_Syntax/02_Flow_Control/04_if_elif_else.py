r'''
==================================================
第 04 课：if...elif...else 多分支  |  if...elif...else
菜单对应：menu.md 第 25 课
==================================================

【本课说明】
多选一：按顺序检查条件，命中一个就跳出不查后面的。

【本课内容】
- elif 语法（可以有多个）
- 成绩等级划分
- 只执行第一个匹配的分支

【如何使用本文件】
1. 运行本文件：uv run python 04_if_elif_else.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- elif = else if 的缩写
- 一旦命中一个分支，后面的全部跳过
- else 可省略
'''


# ===== Learn 1: elif chain =====
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")     # this one runs
elif score >= 70:
    print("Grade: C")     # skipped!
else:
    print("Grade: F")

# ===== Practice 1 =====
# Ask for a number (0-100). Print the letter grade:
#   >= 90 A, >= 80 B, >= 70 C, >= 60 D, else F
# Write your code below ↓

number = int(input("Enter a number (0-100): "))

if number >= 90:
    print("A")
elif number >= 80:
    print("B")
elif number >= 70:
    print("C")
elif number >= 60:
    print("D")
else:
    print("F")

# ===== Learn 2: only the FIRST match runs =====
x = 50
if x > 10:
    print("bigger than 10")    # runs, then stops
elif x > 20:
    print("bigger than 20")    # never checked!

# ===== Practice 2 =====
# Ask for temperature. Classify:
#   >= 35 "Hot", >= 20 "Warm", >= 10 "Cool", else "Cold"
# Write your code below ↓

temp = float(input("Enter temperature: "))

if temp >= 35:
    print("Hot")
elif temp >= 20:
    print("Warm")
elif temp >= 10:
    print("Cool")
else:
    print("Cold")

# ===== Big Exercise: BMI calculator =====
# 1. Ask for weight (kg) and height (m).
# 2. BMI = weight / (height ** 2).
# 3. Print BMI and the category:
#    < 18.5 "Underweight", < 24 "Normal", < 28 "Overweight", else "Obese"
# Write your code below ↓

weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))
bmi = weight / (height ** 2)
print(f"BMI: {bmi:.1f}")
if bmi < 18.5:
    print("Underweight")
elif bmi < 24:
    print("Normal")
elif bmi < 28:
    print("Overweight")
else:
    print("Obese")


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   score = int(input("Score: "))
#   if score >= 90:
#       print("A")
#   elif score >= 80:
#       print("B")
#   elif score >= 70:
#       print("C")
#   elif score >= 60:
#       print("D")
#   else:
#       print("F")
# Practice 2:
#   temp = float(input("Temperature: "))
#   if temp >= 35:
#       print("Hot")
#   elif temp >= 20:
#       print("Warm")
#   elif temp >= 10:
#       print("Cool")
#   else:
#       print("Cold")
# Big Exercise:
#   weight = float(input("Weight (kg): "))
#   height = float(input("Height (m): "))
#   bmi = weight / (height ** 2)
#   print(f"BMI: {bmi:.1f}")
#   if bmi < 18.5:
#       print("Underweight")
#   elif bmi < 24:
#       print("Normal")
#   elif bmi < 28:
#       print("Overweight")
#   else:
#       print("Obese")
