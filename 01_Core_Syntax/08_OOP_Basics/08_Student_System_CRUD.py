r"""
==================================================
第 08 课：面向对象基础：案例（教务系统-修改删除查询）  |  Student System: CRUD
菜单对应：menu.md 第 84 课
==================================================

【本课说明】
CRUD 是四类常见数据操作的缩写：
- Create：创建/添加（上一课）
- Read：查询
- Update：修改
- Delete：删除

本课使用 School 的公开方法完成 CRUD，不直接修改 `_students`。这样可以让对象集中保护自己的数据规则。

【本课内容】
- 按 ID 查询
- 修改学生信息
- 删除学生
- 按姓名关键字搜索
- 设计清晰的成功/失败返回值

【如何使用本文件】
1. 运行本文件：uv run python 08_Student_System_CRUD.py
2. 对每个操作先预测操作前后的学生列表
3. 分别测试存在和不存在的 ID
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 查询失败返回 None，修改和删除失败返回 False
- 修改对象属性后，School 中保存的对象也会反映新状态
- 删除应按唯一 ID，不要按显示名称猜测对象
- 搜索结果是列表，可能为空，也可能有多个对象
"""

from school_system import School, Student


# ===== Learn 1: prepare reusable CRUD data =====
def build_demo_school() -> School:
    school = School("CRUD Academy")
    for student in [
        Student("C001", "Alice", 20),
        Student("C002", "Bob", 21),
        Student("C003", "Alice Chen", 19),
    ]:
        school.add_student(student)
    return school


school = build_demo_school()
print(school.list_students())

# ===== Practice 1 =====
# Query C002, update its name to "Bobby" and age to 22, then print it.
# Also try updating an unknown ID and print the returned Boolean.
# Write your code below ↓


# ===== Learn 2: read and search =====
print(school.get_student("C001"))
print(school.get_student("C999"))
print(school.search_by_name("alice"))

# ===== Practice 2 =====
# Search for "alice" and print every matching Student.
# Search for a name that does not exist and print the empty list.
# Write your code below ↓


# ===== Learn 3: update and delete =====
print(school.update_student("C001", age=21))
print(school.remove_student("C003"))
print(school.remove_student("C999"))
print(school.list_students())

# ===== Big Exercise: complete CRUD workflow =====
# Define run_crud_workflow() -> None that:
#   1. Builds a fresh demo school.
#   2. Adds one new Student.
#   3. Queries that Student by ID.
#   4. Updates the Student's age.
#   5. Searches by part of the name.
#   6. Deletes the Student.
#   7. Prints the final list and confirms the Student is gone.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(school.get_student("C002"))
#   print(school.update_student("C002", name="Bobby", age=22))
#   print(school.get_student("C002"))
#   print(school.update_student("C999", age=30))
# Practice 2:
#   print(school.search_by_name("alice"))
#   print(school.search_by_name("nobody"))
# Big Exercise:
#   def run_crud_workflow() -> None:
#       workflow_school = build_demo_school()
#       new_student = Student("C010", "Dana", 20)
#       workflow_school.add_student(new_student)
#       print(workflow_school.get_student("C010"))
#       workflow_school.update_student("C010", age=21)
#       print(workflow_school.search_by_name("dana"))
#       workflow_school.remove_student("C010")
#       print(workflow_school.list_students())
#       print(workflow_school.get_student("C010"))
#   run_crud_workflow()
