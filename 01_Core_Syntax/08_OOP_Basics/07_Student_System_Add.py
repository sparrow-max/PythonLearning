r"""
==================================================
第 07 课：面向对象基础：案例（教务系统-添加学生信息）  |  Student System: Add Students
菜单对应：menu.md 第 83 课
==================================================

【本课说明】
本课围绕 `School.add_student()` 编写业务流程。流程代码负责准备输入和展示结果，School 对象负责判断 ID 是否重复并保存 Student 对象。

这体现了对象职责：调用者不需要直接操作 School 的内部字典，只需要使用公开方法。

【本课内容】
- 创建 Student 对象
- 调用 School.add_student()
- 处理重复 ID
- 批量添加对象
- 根据返回值展示操作结果

【如何使用本文件】
1. 阅读 `school_system.py` 中的 `add_student()`
2. 运行本文件：uv run python 07_Student_System_Add.py
3. 观察成功添加和重复添加的返回值
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 先创建 Student，再把 Student 对象交给 School
- 重复 ID 应该被拒绝，而不是静默覆盖旧对象
- `True`/`False` 是操作结果，不等于 Student 对象本身
- 批量处理时要逐个检查结果
"""

from school_system import School, Student

# ===== Learn 1: add one object =====
school = School("Python Academy")
alice = Student("S001", "Alice", 20)
print(school.add_student(alice))
print(school.list_students())

# ===== Practice 1 =====
# Create a Student and add it to a School.
# Print the boolean result and the School's student list.
# Write your code below ↓


# ===== Learn 2: reject duplicate IDs =====
duplicate = Student("S001", "Another Alice", 22)
print(school.add_student(duplicate))  # False
print(school.get_student("S001"))  # original Alice remains

# ===== Practice 2 =====
# Try to add two Student objects with the same ID.
# Print both add_student() results and prove that only the first object remains.
# Write your code below ↓


# ===== Learn 3: add a small collection =====
for student in [
    Student("S002", "Bob", 21),
    Student("S003", "Cleo", 19),
]:
    print(f"adding {student.student_id}: {school.add_student(student)}")

print(school.list_students())

# ===== Big Exercise: batch import =====
# Define add_students(school: School, students: list[Student]) -> int.
# Add each Student, count only successful additions, and return that count.
# Test the function with three students containing one duplicate ID.
# Print the count and the final sorted student list.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   practice_school = School("Practice Academy")
#   practice_student = Student("P010", "Dana", 20)
#   print(practice_school.add_student(practice_student))
#   print(practice_school.list_students())
# Practice 2:
#   first = Student("P011", "Eli", 20)
#   second = Student("P011", "Different Eli", 21)
#   print(practice_school.add_student(first))
#   print(practice_school.add_student(second))
#   print(practice_school.list_students())
# Big Exercise:
#   def add_students(school: School, students: list[Student]) -> int:
#       added = 0
#       for student in students:
#           if school.add_student(student):
#               added += 1
#       return added
#   batch_school = School("Batch Academy")
#   batch = [
#       Student("B001", "A", 18),
#       Student("B002", "B", 19),
#       Student("B001", "Duplicate", 20),
#   ]
#   print(add_students(batch_school, batch))
#   print(batch_school.list_students())
