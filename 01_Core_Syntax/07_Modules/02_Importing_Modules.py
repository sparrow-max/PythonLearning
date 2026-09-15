r"""
==================================================
第 02 课：模块：导入模块  |  Modules: Importing Modules
菜单对应：menu.md 第 74 课
==================================================

【本课说明】
标准库已经提供了大量模块。通过 import，可以把这些模块中的功能引入当前文件。

本课重点不是记住所有标准库，而是掌握导入后的“名称在哪里”：
- `import math` 后使用 `math.sqrt()`
- `import statistics as stats` 后使用 `stats.mean()`
- `from math import factorial` 后直接使用 `factorial()`

优先使用清晰、可追踪的导入方式，避免 `from module import *` 把大量未知名称带入当前命名空间。

【本课内容】
- `import module`
- `import module as alias`
- `from module import name`
- `module.name` 命名空间
- 导入标准库模块并组合使用

【如何使用本文件】
1. 运行本文件：uv run python 02_Importing_Modules.py
2. 先指出每个名称来自哪个模块，再运行代码
3. 比较模块导入、别名导入和名称导入的调用写法
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- `import math` 后应该写 `math.sqrt()`，不是直接写 `sqrt()`
- 使用别名后要统一使用别名，例如 `stats.mean()`
- `from module import name` 会把 name 放进当前命名空间，注意命名冲突
- 不要使用通配符导入：`from module import *`
"""

import math
import statistics as stats
from math import factorial
from pathlib import Path

# ===== Learn 1: import a module namespace =====
print(math.sqrt(81))
print(math.ceil(3.2))
print(math.pi)

# The module name makes the source of sqrt clear.
radius = 2.0
circle_area = math.pi * radius**2
print(circle_area)

# ===== Practice 1 =====
# Import math and calculate the diagonal of a rectangle with sides 3 and 4.
# Use math.sqrt() and print the result.
# Write your code below ↓

diagonal = math.sqrt(3**2 + 4**2)
print(diagonal)


# ===== Learn 2: aliases and selected names =====
scores = [80, 90, 100]
print(stats.mean(scores))  # alias: statistics is used as stats
print(stats.median(scores))
print(factorial(5))  # selected name: imported directly from math

# A selected import can be convenient, but it hides the module prefix.
# Choose the form that keeps the code easiest to read.

# ===== Practice 2 =====
# Import statistics with the alias stats and print the mean and median of
# [12, 15, 18, 21]. Keep the alias consistent in both calls.
# Write your code below ↓

import statistics as stats

scores = [12, 15, 18, 21]
print(stats.mean(scores))
print(stats.median(scores))


# ===== Learn 3: combine imported modules =====
# Path represents filesystem paths; it does not read a file automatically.
current_file = Path(__file__)
print(current_file.name)
print(current_file.parent.name)

# Wildcard imports are intentionally avoided:
# from math import *

# ===== Big Exercise: measurement report =====
# Build a report using imported modules:
#   1. Create measurements = [1.2, 2.5, 3.75].
#   2. Use stats.mean() to calculate the average.
#   3. Use math.fsum() to calculate an accurate total.
#   4. Use Path(__file__).name in the report title.
# Return or print a readable multi-line report.
# Write your code below ↓
import math
import statistics as stats
from pathlib import Path

measurements = [1.2, 2.5, 3.75]

average = stats.mean(measurements)
accurate_sum = math.fsum(measurements)

line = [Path(__file__).name]
line.extend([f"{average:.2f}", f"{accurate_sum:.2f}"])

output = "\n".join(line)
print(f"Output:\n{output}")

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   import math
#   diagonal = math.sqrt(3**2 + 4**2)
#   print(diagonal)
# Practice 2:
#   import statistics as stats
#   values = [12, 15, 18, 21]
#   print(stats.mean(values))
#   print(stats.median(values))
# Big Exercise:
#   measurements = [1.2, 2.5, 3.75]
#   average = stats.mean(measurements)
#   total = math.fsum(measurements)
#   title = f"Report for {Path(__file__).name}"
#   print(f"{title}\nAverage: {average}\nTotal: {total}")
