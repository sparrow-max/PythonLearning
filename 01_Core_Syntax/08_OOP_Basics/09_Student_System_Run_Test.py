r"""
==================================================
第 09 课：面向对象基础：案例（教务系统-运行测试）  |  Student System: Run and Test
菜单对应：menu.md 第 85 课
==================================================

【本课说明】
对象系统不仅要能运行，还要验证关键规则。本课使用 Python 内置的 `assert` 编写轻量测试，不依赖第三方测试框架。

测试的基本思路是：
1. 准备一个已知状态。
2. 调用一个方法。
3. 断言返回值和对象状态符合预期。
4. 测试正常情况和边界情况。

【本课内容】
- 用函数组织测试
- 用 assert 验证对象状态
- 测试重复 ID、未知 ID 和删除结果
- 运行多个测试并报告结果
- 集成测试一条完整业务流程

【如何使用本文件】
1. 运行本文件：uv run python 09_Student_System_Run_Test.py
2. 逐个阅读测试函数的准备、操作和断言
3. 故意修改一个断言，观察 AssertionError，再改回正确结果
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `assert condition` 只在 condition 为 False 时失败
- 测试应检查结果，不只是检查 print 有没有输出
- 每个测试最好只验证一个清晰的行为
- 测试函数之间要独立创建数据，避免共享可变状态
"""

from school_system import School, Student


# ===== Learn 1: test Student rules =====
def test_student_creation() -> None:
    student = Student("T001", "Alice", 20)
    assert student.student_id == "T001"
    assert student.name == "Alice"
    assert student.age == 20


def test_student_update() -> None:
    student = Student("T002", "Bob", 21)
    student.update(name="Bobby", age=22)
    assert student.name == "Bobby"
    assert student.age == 22


# ===== Practice 1 =====
# Write test_student_equality() -> None.
# Assert that two Students with the same ID compare equal and two Students
# with different IDs do not compare equal.
# Write your code below ↓


# ===== Learn 2: test School operations =====
def test_school_add_and_duplicate() -> None:
    school = School("Test Academy")
    first = Student("T003", "Cleo", 19)
    duplicate = Student("T003", "Other Cleo", 20)
    assert school.add_student(first) is True
    assert school.add_student(duplicate) is False
    assert school.get_student("T003") == first
    assert len(school) == 1


def test_school_update_and_delete() -> None:
    school = School("Test Academy")
    school.add_student(Student("T004", "Dana", 20))
    assert school.update_student("T004", age=21) is True
    updated = school.get_student("T004")
    assert updated is not None
    assert updated.age == 21
    assert school.remove_student("T004") is True
    assert school.get_student("T004") is None
    assert school.remove_student("T004") is False


# ===== Practice 2 =====
# Write test_school_search() -> None.
# Add two Students whose names contain "lee" and one that does not.
# Assert that search_by_name("lee") returns exactly the two expected objects.
# Write your code below ↓


# ===== Learn 3: run the test functions =====
tests = [
    test_student_creation,
    test_student_update,
    test_school_add_and_duplicate,
    test_school_update_and_delete,
]

for test in tests:
    test()
    print(f"PASS: {test.__name__}")

# ===== Big Exercise: integration test =====
# Write test_complete_student_workflow() -> None that asserts:
#   1. A new school starts empty.
#   2. Adding a Student increases its length to one.
#   3. Updating changes the saved object.
#   4. Searching finds the Student.
#   5. Deleting removes the Student.
# Add your test to the tests list and run the file.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def test_student_equality() -> None:
#       assert Student("E001", "A", 20) == Student("E001", "Other", 21)
#       assert Student("E001", "A", 20) != Student("E002", "A", 20)
# Practice 2:
#   def test_school_search() -> None:
#       school = School("Search Academy")
#       first = Student("S1", "Lee One", 18)
#       second = Student("S2", "Lee Two", 19)
#       school.add_student(first)
#       school.add_student(second)
#       school.add_student(Student("S3", "Alex", 20))
#       assert school.search_by_name("lee") == [first, second]
# Big Exercise:
#   def test_complete_student_workflow() -> None:
#       school = School("Integration Academy")
#       student = Student("I001", "Iris", 20)
#       assert len(school) == 0
#       assert school.add_student(student) is True
#       assert len(school) == 1
#       assert school.update_student("I001", age=21) is True
#       assert school.get_student("I001").age == 21
#       assert school.search_by_name("iris") == [student]
#       assert school.remove_student("I001") is True
#       assert len(school) == 0
#   tests.append(test_complete_student_workflow)
#   test_complete_student_workflow()
#   print("PASS: test_complete_student_workflow")
