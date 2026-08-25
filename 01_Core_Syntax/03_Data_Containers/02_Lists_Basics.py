r'''
==================================================
第 02 课：列表 list：介绍  |  Lists: Basics
菜单对应：menu.md 第 37 课
==================================================

【本课说明】
列表是最常用的有序、可变数据容器。

【本课内容】
- 创建列表
- 索引与负索引
- 修改、添加和删除元素
- 成员判断与长度

【如何使用本文件】
1. 运行本文件：uv run python 02_Lists_Basics.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 索引从 0 开始
- 最后一个元素可以用 -1
- 访问不存在的索引会产生 IndexError
'''

# ===== Learn 1: create and access a list =====
colors = ["red", "green", "blue"]
print(colors[0])       # red
print(colors[-1])      # blue
print(len(colors))     # 3
print("green" in colors)

# ===== Practice 1 =====
# Given animals = ["cat", "dog", "bird"]:
#   1. Print the first and last animal.
#   2. Change "dog" to "fish".
#   3. Print the final list and its length.
# Write your code below ↓

animals = ["cat", "dog", "bird"]

print(animals[0])
print(animals[-1])

animals[1] = "fish"

print(animals,len(animals),sep="\n")

# ===== Learn 2: change a list =====
numbers = [10, 20, 30]
numbers[1] = 99                 # modify by index
numbers.append(40)              # add one item at the end
numbers.insert(0, 5)             # insert before index 0
removed = numbers.pop()          # remove and return the last item
print(numbers)
print(f"Removed: {removed}")

# ===== Practice 2 =====
# Start with names = ["Alice", "Bob"].
#   1. Append "Charlie".
#   2. Insert "Zoe" at the beginning.
#   3. Remove "Bob".
#   4. Print the final list.
# Write your code below ↓

names = ["Alice", "Bob"]

names.append("Charlie")

names.insert(0, "Zoe")

names.remove("Bob")

print(names)

# ===== Big Exercise: playlist =====
# Create a playlist with three song names.
# Then perform these operations:
#   1. Add one song to the end.
#   2. Insert one song at position 1.
#   3. Replace the first song.
#   4. Remove the last song with pop() and print it.
#   5. Print the final playlist and its length.
# Write your code below ↓

playlist = ["Song A", "Song B", "Song C"]

playlist.append("Song D")

playlist.insert(1, "New Song")

playlist[0] = "Replacement"

pop_song = playlist.pop()
print(f"Removed: {pop_song}")

print(playlist, len(playlist))


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   animals = ["cat", "dog", "bird"]
#   print(animals[0], animals[-1])
#   animals[1] = "fish"
#   print(animals, len(animals))
# Practice 2:
#   names = ["Alice", "Bob"]
#   names.append("Charlie")
#   names.insert(0, "Zoe")
#   names.remove("Bob")
#   print(names)
# Big Exercise:
#   playlist = ["Song A", "Song B", "Song C"]
#   playlist.append("Song D")
#   playlist.insert(1, "New Song")
#   playlist[0] = "Opening Song"
#   print(f"Removed: {playlist.pop()}")
#   print(playlist, len(playlist))
