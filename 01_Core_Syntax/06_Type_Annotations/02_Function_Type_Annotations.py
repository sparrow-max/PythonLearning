r"""
==================================================
第 02 课：类型注解：函数的类型注解  |  Function Type Annotations
菜单对应：menu.md 第 72 课
==================================================

【本课说明】
函数类型注解用于说明参数应该接收什么类型，以及函数应该返回什么类型。

基本形式是：
    def function_name(parameter: ParameterType) -> ReturnType:
        ...

类型注解主要帮助读者、IDE 和静态检查器理解函数接口。它不会自动转换传入值，也不会替代实际的运行时校验。

【本课内容】
- 参数类型注解
- 返回值注解
- None 返回值
- 容器与可选参数的注解
- Callable：把函数作为参数时的注解
- 使用 __annotations__ 查看函数注解

【如何使用本文件】
1. 运行本文件：uv run python 02_Function_Type_Annotations.py
2. 先阅读每个函数的“接口”：参数类型和返回类型
3. 预测函数会收到什么值、返回什么值，再运行示例
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `-> str` 只是返回值说明，不会把返回值自动转换成字符串
- 需要返回空值时写 `-> None`，并使用 `return` 或不写返回值
- `list[int]` 描述元素类型；`Callable[[int], str]` 描述函数接口
- 参数有默认值不等于参数可以接受任意类型
"""

from collections.abc import Callable

# ===== Learn 1: parameter and return annotations =====
"""
这段代码定义了一个名为 greet 的函数，函数中使用了类型注解（Type Annotations）：

name: str：表示参数 name 预期是字符串类型
punctuation: str = "!"：表示参数 punctuation 预期是字符串类型，默认值为 "!"
-> str：表示函数预期返回一个字符串类型的值
"""


def greet(name: str, punctuation: str = "!") -> str:
    return f"Hello, {name}{punctuation}"


print(greet("Alice"))
print(greet("Bob", "."))
print(greet.__annotations__)

# An annotation does not perform conversion. This value is already a string:
text = "3"
print(greet(text))

# ===== Practice 1 =====
# Define float_multiply(left: float, right: float) -> float.
# Return left * right and print the result of float_multiply(2.5, 4).
# Also print float_multiply.__annotations__.
# Write your code below ↓


def float_multiply(left: float, right: float) -> float:
    return left * right


print(float_multiply(2.5, 4))
print(float_multiply.__annotations__)


# ===== Learn 2: containers and None in function interfaces =====
def average(scores: list[float]) -> float:
    return sum(scores) / len(scores)


def split_name(full_name: str) -> tuple[str, str]:
    first, last = full_name.split(maxsplit=1)
    return first, last


def find_tag(tags: list[str], wanted: str) -> str | None:
    if wanted in tags:
        return wanted
    return None


print(average([80.0, 90.0, 100.0]))
print(split_name("Ada Lovelace"))
print(find_tag(["python", "typing"], "typing"))
print(find_tag(["python", "typing"], "java"))

# ===== Practice 2 =====
# Define format_profile(name: str, tags: list[str] | None = None) -> str.
# If tags is None, use an empty list. Return a string such as:
# "Alice: python, beginner"
# Test one call with tags and one call using the default.
# Write your code below ↓


def format_profile(name: str, tags: list[str] | None = None) -> str:
    if tags is None:
        tags = []
    return f"{name}: {', '.join(tags)}"


print(format_profile("Alice", ["python", "typing"]))
print(format_profile("Bob"))


# ===== Learn 3: annotate callable parameters =====
def apply_operation(
    left: int,
    right: int,
    operation: Callable[[int, int], int],
) -> int:
    return operation(left, right)


def add(left: int, right: int) -> int:
    return left + right


def multiply(left: int, right: int) -> int:
    return left * right


print(apply_operation(3, 4, add))
print(apply_operation(3, 4, multiply))


# `*scores: float` documents the type of each collected argument.
def total(*scores: float) -> float:
    return sum(scores)


print(total(2.5, 3.0, 4.5))

# ===== Big Exercise: typed score report =====
# Define build_score_report(
#     title: str,
#     scores: list[float],
#     formatter: Callable[[float], str],
# ) -> str.
# The returned string should contain the title on the first line and one
# formatted score on each following line. Do not print inside the function.
# Define format_score(score: float) -> str, call build_score_report(), and print
# the returned report. Also print build_score_report.__annotations__.
# Write your code below ↓


def build_score_report(
    title: str, scores: list[float], formatter: Callable[[float], str]
) -> str:
    lines = [title]
    for score in scores:
        lines.append(formatter(score))
    return "\n".join(lines)


def format_score(score: float) -> str:
    return f"{score:.2f}"


print(build_score_report("Scores", [1.2345, 2.3456, 3.4567], format_score))
print(build_score_report.__annotations__)

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def multiply(left: float, right: float) -> float:
#       return left * right
#   print(multiply(2.5, 4))
#   print(multiply.__annotations__)
# Practice 2:
#   def format_profile(name: str, tags: list[str] | None = None) -> str:
#       if tags is None:
#           tags = []
#       return f"{name}: {', '.join(tags)}"
#   print(format_profile("Alice", ["python", "beginner"]))
#   print(format_profile("Bob"))
# Big Exercise:
#   def build_score_report(
#       title: str,
#       scores: list[float],
#       formatter: Callable[[float], str],
#   ) -> str:
#       lines = [title]
#       for score in scores:
#           lines.append(formatter(score))
#       return "\n".join(lines)
#   def format_score(score: float) -> str:
#       return f"{score:.1f}"
#   report = build_score_report("Scores", [82.5, 91.0], format_score)
#   print(report)
#   print(build_score_report.__annotations__)
