r'''
==================================================
第 16 课：集合案例  |  Sets: Case Study
菜单对应：menu.md 第 51 课
==================================================

【本课说明】
用集合完成集合运算、标签分析和数据去重。

【本课内容】
- union 并集
- intersection 交集
- difference 差集
- symmetric_difference 对称差集

【如何使用本文件】
1. 运行本文件：uv run python 16_Sets_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 集合运算结果仍然是集合
- 集合元素必须是可哈希对象
- 需要稳定显示时使用 sorted()
'''

# ===== Learn 1: set operations =====
from xxlimited import new


python_students = {"Alice", "Bob", "Charlie"}
ai_students = {"Bob", "Charlie", "Diana"}

print(sorted(python_students | ai_students))       # union
print(sorted(python_students & ai_students))       # intersection
print(sorted(python_students - ai_students))       # only Python
print(sorted(python_students ^ ai_students))       # in exactly one set

# ===== Practice 1 =====
# Given morning = {"Alice", "Bob", "Charlie"}
# and afternoon = {"Bob", "Diana"}:
# print all students, students in both sessions, and morning-only students.
# Write your code below ↓

morning = {"Alice", "Bob", "Charlie"}
afternoon = {"Bob", "Diana"}

print(f"All students:{sorted(morning|afternoon)}")

print(f"Students in both sessions:{sorted(morning & afternoon)}")

print(f"Morning-only students:{sorted(morning - afternoon)}")

# ===== Learn 2: compare permissions =====
required = {"read", "write"}
given = {"read", "write", "delete"}
print(required <= given)      # required is a subset of given
print(given >= required)      # given is a superset of required
print(given - required)       # extra permissions

# ===== Practice 2 =====
# Given old_tags = {"python", "web", "api"}
# and new_tags = {"python", "data", "api"}:
# print added tags and removed tags.
# Write your code below ↓

old_tags = {"python", "web", "api"}
new_tags = {"python", "data", "api"}

print(old_tags ^ new_tags)

# ===== Big Exercise: course overlap =====
# Given three course enrollment sets:
#   python = {"Alice", "Bob", "Charlie", "Eve", "Jesus"}
#   data = {"Bob", "Charlie", "Diana", "Jesus"}
#   web = {"Alice", "Diana", "Eve", "Jesus"}
# Print:
#   1. students taking all three courses
#   2. students taking Python but not Data
#   3. students taking at least one course
#   4. students taking exactly one course
# Write your code below ↓
python = {"Alice", "Bob", "Charlie", "Eve", "Jesus"}
data = {"Bob", "Charlie", "Diana", "Jesus"}
web = {"Alice", "Diana", "Eve", "Jesus"}


print(python & data & web)

print(python - data)

print(python|data|web)

print(python ^ data ^ web)  # symmetric difference 当出现三个集合的对称差运算时，它不表示恰好出现在其中一个而是出现在其中奇数个的对象

print({student for student in python|data|web if sum(student in course for course in (python, data, web)) == 1})

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   morning = {"Alice", "Bob", "Charlie"}
#   afternoon = {"Bob", "Diana"}
#   print(sorted(morning | afternoon))
#   print(sorted(morning & afternoon))
#   print(sorted(morning - afternoon))
# Practice 2:
#   old_tags = {"python", "web", "api"}
#   new_tags = {"python", "data", "api"}
#   print(sorted(new_tags - old_tags))
#   print(sorted(old_tags - new_tags))
# Big Exercise:
#   python = {"Alice", "Bob", "Charlie", "Eve"}
#   data = {"Bob", "Charlie", "Diana"}
#   web = {"Alice", "Diana", "Eve"}
#   all_three = python & data & web
#   all_students = python | data | web
#   exactly_one = (python ^ data ^ web)  # inspect carefully for three sets
#   exactly_one = {student for student in all_students
#                  if sum(student in course for course in (python, data, web)) == 1}
#   print(sorted(all_three))
#   print(sorted(python - data))
#   print(sorted(all_students))
#   print(sorted(exactly_one))
