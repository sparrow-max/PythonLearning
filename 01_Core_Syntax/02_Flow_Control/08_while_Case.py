r'''
==================================================
第 08 课：while 循环案例  |  while Loop Case
菜单对应：menu.md 第 29 课
==================================================

【本课说明】
用 while 解决实际问题：用户交互、累加、找规律。

【本课内容】
- 反复询问直到满足条件
- 密码验证（限 3 次）

【如何使用本文件】
1. 运行本文件：uv run python 08_while_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- while True + break 是常见模式
- 用计数器限制重试次数
'''


# ===== Learn 1: keep asking until valid =====
password = ""
while password != "123456":
    password = input("Enter password: ")
print("Access granted!")

# ===== Practice 1 =====
# Keep asking for a number until the user enters a positive number.
# Then print "Got it: N".
# Write your code below ↓

N = int(input("N:"))

while N <= 0:
    N = int(input("N:"))
print(f"Got it: {N}")


# ===== Learn 2: retry with limit =====
attempts = 0
while attempts < 3:
    pwd = input("Password: ")
    if pwd == "secret":
        print("Welcome!")
        break
    attempts += 1
    print(f"Wrong! {3 - attempts} tries left")
if attempts == 3:
    print("Account locked.")

# ===== Practice 2 =====
# Ask the user to guess a secret number (e.g. 42).
# Keep asking until they get it right. Print "Too high" or "Too low" as hints.
# Write your code below ↓
import random

secret_num = random.randint(1,100)

answer = int(input("Enter the answer: "))

while answer != secret_num:
    if answer < secret_num:
        print("Too low")
    elif answer > secret_num:
        print("Too high")
    answer = int(input("Enter the answer: "))

print("Correct!")


# ===== Big Exercise =====
# A mini ATM:
# 1. balance = 1000
# 2. while True: ask "1.Deposit  2.Withdraw  3.Balance  4.Quit"
# 3. Deposit: ask amount, balance += amount
# 4. Withdraw: ask amount, if balance >= amount: balance -= amount, else "Insufficient"
# 5. Balance: print balance
# 6. Quit: break
# Write your code below ↓

balance:float = 1000

while True:
    option = int(input("1.Deposit  2.Withdraw  3.Balance  4.Quit: (Please in 1/2/3/4)"))
    if option == 1:
        amount = float(input("amount:"))
        balance += amount
        print(f"Option completed!Your balance now is {balance:.2f}")
    elif option == 2:
        amount = float(input("amount:"))
        if balance >= amount:
            balance -= amount
            print(f"Option completed!Your balance now is {balance:.2f}")
        else:
            print("Insufficient balance")
    elif option == 3:
        print(f"Your balance is {balance:.2f}")
    elif option == 4:
        break
    else:
        print("Invalid option")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   while True:
#       n = int(input("Enter a positive number: "))
#       if n > 0:
#           print(f"Got it: {n}")
#           break
# Practice 2:
#   secret = 42
#   while True:
#       guess = int(input("Guess: "))
#       if guess == secret:
#           print("Correct!")
#           break
#       elif guess > secret:
#           print("Too high")
#       else:
#           print("Too low")
# Big Exercise:
#   balance = 1000
#   while True:
#       choice = input("1.Deposit 2.Withdraw 3.Balance 4.Quit: ")
#       if choice == "1":
#           amount = float(input("Amount: "))
#           balance += amount
#       elif choice == "2":
#           amount = float(input("Amount: "))
#           if balance >= amount:
#               balance -= amount
#           else:
#               print("Insufficient funds")
#       elif choice == "3":
#           print(f"Balance: {balance}")
#       elif choice == "4":
#           print("Goodbye!")
#           break
