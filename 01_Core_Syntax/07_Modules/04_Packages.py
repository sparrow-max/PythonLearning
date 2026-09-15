r"""
==================================================
第 04 课：模块：包（package）  |  Modules: Packages
菜单对应：menu.md 第 76 课
==================================================

【本课说明】
当项目中的模块越来越多时，可以用目录把相关模块组织成一个包（package）。本课使用真实的 `study_tools` 包：

    study_tools/
        __init__.py
        formatting.py
        metrics.py

`__init__.py` 表明目录是一个可导入的包，并可以重新导出包的公共 API。包内部通常使用相对导入，例如 `from .formatting import format_report`。

【本课内容】
- 包目录与 `__init__.py`
- 从包导入公共函数
- 从子模块导入具体名称
- 使用模块路径访问功能
- `__init__.py` 如何组织公共 API

【如何使用本文件】
1. 从项目根目录运行：uv run python 01_Core_Syntax/07_Modules/04_Packages.py
2. 同时阅读 `study_tools/__init__.py`、`formatting.py` 和 `metrics.py`
3. 对比“从包导入”和“从子模块导入”的路径
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `study_tools` 是包，`study_tools.metrics` 是包中的子模块
- 包内部的相对导入要使用点号，例如 `from .metrics import mean`
- `__init__.py` 中导出的名称应该代表稳定、公开的接口
- 不要为了方便把所有内部名称都导出
"""

from study_tools import bullet_list, format_report, mean, metrics
from study_tools.formatting import bullet_list as submodule_bullet_list

# ===== Learn 1: import the package API =====
scores = [82.0, 91.5, 88.0]
print(mean(scores))
print(bullet_list(["Learn modules", "Practice imports"]))
print(format_report("Course Report", ["Modules", "Packages"]))

# ===== Practice 1 =====
# Use mean() from the study_tools package to calculate the mean of
# [70.0, 85.0, 95.0]. Print the result.
# Write your code below ↓

from study_tools import mean

print(mean([70.0, 85.0, 95.0]))


# ===== Learn 2: import from a submodule =====
print(metrics.highest(scores))
print(submodule_bullet_list(["from study_tools.formatting", "direct submodule access"]))

# The package API and the submodule path can expose related functionality.

# ===== Practice 2 =====
# Use metrics.highest() to find the highest value in [12.5, 18.0, 15.5].
# Print the result and explain in a comment that metrics is a submodule.
# Write your code below ↓

print(metrics.highest([12.5, 18.0, 15.5]))


# ===== Learn 3: package-level re-exports =====
# study_tools/__init__.py imports selected names from its submodules and puts
# them in __all__. That lets callers write:
# from study_tools import mean
# instead of importing study_tools.metrics.mean directly.

# ===== Big Exercise: package-backed dashboard =====
# Define build_dashboard(title: str, scores: list[float]) -> str.
# Use:
#   - mean(scores) for the average
#   - metrics.highest(scores) for the maximum
#   - bullet_list() for two detail lines
#   - format_report() to combine the title and lines
# Return the report instead of printing inside the function.
# Call it with [72.5, 88.0, 91.5] and print the returned dashboard.
# Write your code below ↓

def build_dashboard(title: str, scores: list[float]) -> str:
    details = bullet_list([
        f"Average: {mean(scores):.1f}",
        f"Highest: {metrics.highest(scores):.1f}",
    ])
    return format_report(title, [details])


print(build_dashboard("Exam Dashboard", [72.5, 88.0, 91.5]))


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(mean([70.0, 85.0, 95.0]))
# Practice 2:
#   print(metrics.highest([12.5, 18.0, 15.5]))
#   # metrics is the study_tools.metrics submodule.
# Big Exercise:
#   def build_dashboard(title: str, scores: list[float]) -> str:
#       details = bullet_list([
#           f"Average: {mean(scores):.1f}",
#           f"Highest: {metrics.highest(scores):.1f}",
#       ])
#       return format_report(title, [details])
#   print(build_dashboard("Exam Dashboard", [72.5, 88.0, 91.5]))
