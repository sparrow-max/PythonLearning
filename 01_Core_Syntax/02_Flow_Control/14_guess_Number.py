r'''
==================================================
第 14 课：猜数字游戏  |  Guess the Number Game
菜单对应：menu.md 第 35 课
==================================================

【本课说明】
综合案例：随机数 + while + if/elif + break 的完整小游戏。

【本课内容】
- random.randint() 生成随机数
- while True + break 游戏循环
- 猜大/猜小提示

【如何使用本文件】
1. 运行本文件：uv run python 14_guess_Number.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- import random 后才能用 randint
- break 用来在猜对时退出循环
- 记录猜测次数增加趣味
'''


import random

# ===== Learn 1: random numbers =====
answer = random.randint(1, 100)     # random int from 1 to 100 (inclusive)
print(f"(debug) answer is {answer}")

dice = random.randint(1, 6)
print(f"You rolled: {dice}")

# ===== Practice 1 =====
# Simulate rolling two dice and print their sum.
# Write your code below ↓

num1 = random.randint(1,100)

num2 = random.randint(1,100)

answer = num1 + num2

print(f"{num1} + {num2} = {answer}")

# ===== Learn 2: the full guessing game =====
attempts = 0

print("Guess a number between 1 and 100!")

while True:
    guess = int(input("Your guess: "))
    attempts += 1

    if guess == answer:
        print(f"Correct! You got it in {attempts} tries.")
        break
    elif guess > answer:
        print("Too high!")
    else:
        print("Too low!")

# ===== Practice 2 =====
# Add a limit of 7 guesses to the game above.
# If the user uses all 7 guesses, print "Game over! The answer was N."
# Write your code below ↓

import random

ans = random.randint(1, 100)
attempts = 0

while True:
    if attempts > 7:
        print(f"Game over! The answer was {ans}.")
        break
    guess = int(input("Enter your guess:"))
    attempts += 1
    if guess == ans:
        print(f"Game over! You used {attempts} tries.")
        break
    elif guess > ans:
        print("Too high!")
    else:
        print("Too low!")

# ===== Big Exercise: enhanced guessing game =====
# Build a full game:
# 1. Generate a random number 1-100.
# 2. Give the player at most 7 guesses.
# 3. After each wrong guess: print "Too high" or "Too low"
#    and how many guesses are left.
# 4. If they win, print "You win! Used N tries."
# 5. If they lose, print "Game over! Answer was N." and ask
#    "Play again? (y/n)". If "y", start a new round.
# Write your code below ↓

import random

n = random.randint(1, 100)

attempts = 0

while True:

    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > n:
        print(f"Too high! There are {7 - attempts} guesses left.")
    elif guess < n:
        print(f"Too low! There are {7 - attempts} guesses left.")
    else:
        print(f"You win! Used {attempts} tries.")

        Keepon = input("Play again? (y/n):")

        if Keepon == "y":
            n = random.randint(1, 100)
            attempts = 0
            continue
        else:
            break
    if attempts >= 7:
        print(f"Game over! Answer was {n}.")

        Keepon = input("Play again? (y/n):")

        if Keepon == "y":
            n = random.randint(1, 100)
            attempts = 0
            continue
        else:
            break

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   d1 = random.randint(1, 6)
#   d2 = random.randint(1, 6)
#   print(f"Dice: {d1} + {d2} = {d1 + d2}")
# Practice 2:
#   answer = random.randint(1, 100)
#   for attempt in range(1, 8):
#       guess = int(input("Your guess: "))
#       if guess == answer:
#           print(f"Correct! You got it in {attempt} tries.")
#           break
#       elif guess > answer:
#           print("Too high!")
#       else:
#           print("Too low!")
#       print(f"{7 - attempt} guesses left")
#   else:
#       print(f"Game over! The answer was {answer}.")
# Big Exercise:
#   while True:
#       answer = random.randint(1, 100)
#       won = False
#       for attempt in range(1, 8):
#           guess = int(input("Your guess: "))
#           if guess == answer:
#               print(f"You win! Used {attempt} tries.")
#               won = True
#               break
#           elif guess > answer:
#               print("Too high!")
#           else:
#               print("Too low!")
#           print(f"{7 - attempt} guesses left")
#       if not won:
#           print(f"Game over! Answer was {answer}.")
#       again = input("Play again? (y/n): ")
#       if again != "y":
#           print("Thanks for playing!")
#           break
