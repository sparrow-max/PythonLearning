r'''
==================================================
第 06 课：面向对象基础：案例（教务系统-准备）  |  Student System: Preparation
菜单对应：menu.md 第 82 课
==================================================

【本课说明】
从本课开始，使用 `school_system.py` 中的 `Student` 和 `School` 类实现一个小型教务系统。

先理解数据模型，再编写操作流程：
- `Student` 表示一名学生，负责保存和更新自己的信息
- `School` 表示学生集合，负责按 ID 添加、查询、修改和删除学生
- `School._students` 使用字典按 ID 存储对象，查找平均复杂度更低

后续三课会分别演示添加、CRUD 操作和集成测试。

【本课内容】
- 从支持模块导入类
- 创建 Student 和 School 实例
- 对象之间的组合关系
- 用字典管理对象集合
- 区分模型职责和流程代码

【如何使用本文件】
1. 阅读 `school_system.py` 中的两个类
2. 运行本文件：uv run python 06_Student_System_Preparation.py
3. 观察 Student 对象的属性，以及 School 保存对象的方式
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `school.add_student(student)` 保存的是 Student 对象，不是只保存姓名字符串
- 学生 ID 应该唯一，重复 ID 不应覆盖原对象
- School 负责管理集合，Student 负责自己的字段更新
- 不要在业务流程中直接修改 `_students`，优先使用公开方法
'''

from school_system import School, Student

# ===== Learn 1: create the domain objects =====
school = School("Python Academy")
alice = Student("S001", "Alice", 20)
bob = Student("S002", "Bob", 21)

print(alice)
print(repr(bob))
print(school)
print(school.__dict__)

# ===== Practice 1 =====
# Create a School named "Practice Academy" and one Student with your own
# ID, name, and age. Print the student and the school.
# Write your code below ↓


# ===== Learn 2: compose objects =====
print(school.add_student(alice))
print(school.add_student(bob))
print(school.get_student("S001"))
print(school.list_students())
print(len(school))

# ===== Practice 2 =====
# Add a second student to your Practice Academy.
# Query that student by ID and print the returned object.
# Write your code below ↓


# ===== Learn 3: define responsibilities before workflows =====
# Student.update() changes one student's own state.
# School.add_student() and School.get_student() manage the collection.
alice.update(age=21)
print(alice)

# ===== Big Exercise: prepare a seed school =====
# Create a School named "Seed Academy" and add three Student objects.
# Print the school, the number of students, and every Student in ID order.
# Add a comment explaining why the School stores a dictionary of Student
# objects instead of three separate name variables.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   practice_school = School("Practice Academy")
#   practice_student = Student("P001", "Casey", 19)
#   print(practice_student)
#   print(practice_school)
# Practice 2:
#   second = Student("P002", "Drew", 20)
#   practice_school.add_student(second)
#   print(practice_school.get_student("P002"))
# Big Exercise:
#   seed_school = School("Seed Academy")
#   for student in [
#       Student("S003", "Cleo", 19),
#       Student("S001", "Alice", 20),
#       Student("S002", "Ben", 21),
#   ]:
#       seed_school.add_student(student)
#   print(seed_school)
#   print(len(seed_school))
#   print(seed_school.list_students())
#   # A dictionary gives each student a unique ID key and supports lookup.
