r'''
==================================================
第 03 课：模块：自定义模块  |  Modules: Custom Modules
菜单对应：menu.md 第 75 课
==================================================

【本课说明】
当多个程序需要复用同一组函数时，可以把函数放进单独的 `.py` 文件，再从其他文件导入。

本课会使用同目录下的两个真实模块：
- `number_tools.py`：数字处理函数
- `text_tools.py`：文本处理函数

这不是把代码复制粘贴到当前文件，而是让当前文件通过模块名称访问另一个文件中的定义。

【本课内容】
- 导入同目录自定义模块
- `import module` 与 `from module import name`
- 使用别名访问模块
- 自定义模块中的 `__name__`
- 支持模块中的主程序保护

【如何使用本文件】
1. 从项目根目录运行：uv run python 01_Core_Syntax/07_Modules/03_Custom_Modules.py
2. 同时阅读 `number_tools.py` 和 `text_tools.py`
3. 追踪每个函数来自哪个文件
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 导入文件名时不要写 `.py` 后缀
- `import number_tools` 后要使用 `number_tools.clamp()`
- `from text_tools import normalize` 后才能直接使用 `normalize()`
- 支持模块中的测试代码应放在 `if __name__ == "__main__"` 下，避免导入时产生意外输出
'''

import number_tools
import number_tools as nt
from number_tools import average as mean_number
from text_tools import make_slug, normalize, word_count

# ===== Learn 1: import a sibling module =====
raw_text = "  Python   Modules  "
cleaned_text = normalize(raw_text)

print(cleaned_text)
print(word_count(raw_text))
print(make_slug(raw_text))
print(number_tools.clamp(120, 0, 100))
print(number_tools.is_even(8))

# The module object has its own name and namespace.
print(number_tools.__name__)

# ===== Practice 1 =====
# Use number_tools.clamp() to keep 135 inside the range 0 to 100.
# Use number_tools.is_even() to test 42. Print both results.
# Write your code below ↓
print(number_tools.clamp(135, 0, 100))
print(number_tools.is_even(42))

# ===== Learn 2: import selected names and aliases =====
values = [10.0, 20.0, 30.0]
print(mean_number(values))
print(nt.average(values))

# The two names refer to the same custom function through different paths.

# ===== Practice 2 =====
# Use make_slug() and word_count() from text_tools to process:
#   "  Learn Python Modules  "
# Print the slug and the word count.
# Write your code below ↓

print(make_slug("  Learn Python Modules  "))
print(word_count("  Learn Python Modules  "))

# ===== Learn 3: keep module self-tests out of imports =====
# number_tools.py and text_tools.py contain small self-tests under:
# if __name__ == "__main__":
# Therefore importing them above does not print their self-test output.
# Run one support file directly to see the difference:
# uv run python 01_Core_Syntax/07_Modules/number_tools.py

# ===== Big Exercise: imported text summary =====
# Define summarize_text(text: str) -> str that uses imported helpers to return:
#   - normalized text
#   - word count
#   - a slug
#   - the average length of the normalized words
# Use number_tools.average() for the average length.
# Call it with a sample sentence and print the returned summary.
# Write your code below ↓

def summarize_text(text: str) -> str:
    ntext = normalize(text)
    words = ntext.split()
    word_count = len(words)
    average_length = number_tools.average([float(len(word)) for word in words])
    slug = make_slug(text)
    return (
        f"Text: {ntext}\n"
        f"Words: {word_count}\n"
        f"Slug: {slug}\n"
        f"Average length: {average_length:.1f}"
    )

print(summarize_text("  Learn Python Modules  "))


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   print(number_tools.clamp(135, 0, 100))
#   print(number_tools.is_even(42))
# Practice 2:
#   sample = "  Learn Python Modules  "
#   print(make_slug(sample))
#   print(word_count(sample))
# Big Exercise:
#   def summarize_text(text: str) -> str:
#       cleaned = normalize(text)
#       words = cleaned.split()
#       average_length = number_tools.average([float(len(word)) for word in words])
#       return (
#           f"Text: {cleaned}\n"
#           f"Words: {len(words)}\n"
#           f"Slug: {make_slug(text)}\n"
#           f"Average word length: {average_length:.1f}"
#       )
#   print(summarize_text("Python modules make reuse easier"))
