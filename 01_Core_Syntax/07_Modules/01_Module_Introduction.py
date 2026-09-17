r"""
==================================================
第 01 课：模块：介绍  |  Modules: Introduction
菜单对应：menu.md 第 73 课
==================================================

【本课说明】
一个 Python 文件就是一个模块（module）。模块可以保存变量、函数和类，并通过导入让其他文件复用这些定义。

模块不仅是“代码文件”，还拥有自己的命名空间。模块中的名称默认属于该模块，不会自动污染导入者的全局命名空间。

本课还会学习 `__name__` 和 `if __name__ == "__main__"`。这是区分“直接运行文件”和“被其他文件导入”的关键模式。

【本课内容】
- 模块的含义与命名空间
- `__name__` 的两种常见值
- `__file__` 与当前模块文件
- `main()` 函数和主程序保护
- 为什么模块应该避免在导入时执行不必要的操作

【如何使用本文件】
1. 运行本文件：uv run python 01_Module_Introduction.py
2. 观察直接运行时 `__name__` 的值
3. 阅读主程序保护结构，注意缩进范围
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 直接运行文件时，`__name__` 通常等于 `"__main__"`
- 文件被导入时，`__name__` 通常等于模块名
- `if __name__ == "__main__":` 不是装饰语法，而是普通条件判断
- 被导入的模块会执行顶层代码，所以可复用定义应放在函数中
"""

from pathlib import Path

# ===== Learn 1: a file has a module identity =====
"""
这段 Python 代码演示了模块（module）的基本概念，包括模块的命名空间和模块级变量。

逐部分解析
1. 函数定义

PYTHON
    def describe_module() -> str:
        return f"name={__name__}, file={Path(__file__).name}"

-> str：类型注解，表明该函数返回一个字符串。

__name__：Python 内置变量，表示当前模块的名称。

如果该文件是直接运行的，__name__ 的值为 "__main__"。
如果该文件是被导入的，__name__ 的值为模块的文件名（不含 .py 后缀）。

__file__：当前模块的文件路径。

Path(__file__).name：通过 pathlib.Path 提取文件名部分（例如 introduction.py）。
f-string：格式化字符串，用于将变量值嵌入到字符串中。
⚠️ 注意：该函数使用了 Path，因此文件顶部需要 from pathlib import Path 才能正常运行。

2. 调用函数

PYTHON
    print(describe_module())

直接运行此文件时，会输出类似：

TEXT
    name=__main__, file=introduction.py

3. 模块级变量

PYTHON
    # A module has its own namespace. This name belongs to this file:
    module_message = "defined in the introduction module"
    print(module_message)

module_message 是定义在模块顶层（模块作用域）的变量。
每个 Python 文件都是一个独立的模块，拥有自己的命名空间（namespace）。
该变量只能通过 import 该模块后使用 模块名.module_message 来访问，或在模块内部直接使用。
输出结果：

TEXT
    defined in the introduction module

核心概念总结
    概念	               说明
模块（Module）	一个 .py 文件就是一个模块
命名空间（Namespace）	每个模块拥有独立的变量作用域

__name__	标识模块名，可用于区分"直接运行"与"被导入"
__file__	当前模块的路径

模块级变量	在模块顶层定义的变量，属于该模块的命名空间
常见的应用模式
利用 __name__ 可以让模块在被直接运行时执行测试代码，而在被导入时不执行：

PYTHON
    if __name__ == "__main__":
        # 仅在直接运行时执行
        print("作为主程序运行")
"""


def describe_module() -> str:
    return f"name={__name__}, file={Path(__file__).name}"


print(describe_module())

# A module has its own namespace. This name belongs to this file:
module_message = "defined in the introduction module"
print(module_message)

# ===== Practice 1 =====
# Define module_label: str using the current module name.
# Print module_label and explain in a comment what value you expect when
# this file is run directly.
# Write your code below ↓

module_label: str = __name__
print(module_label)

# 当直接运行该文件时，__name__ 的值为 "__main__"
# 当作为模块导入时，__name__ 的值为模块的文件名（不含 .py 后缀）

# ===== Learn 2: protect script-only behavior =====
# def main() -> None:
#     print("main() is running")
#     print(f"direct execution: {__name__ == '__main__'}")


# This block runs when the file is executed as a script.
# It does not run automatically when another module imports this file.
# if __name__ == "__main__":
#     main()

# ===== Practice 2 =====
# Define run_demo() -> None that prints one short demonstration message.
# Add a main guard that calls run_demo() only when this file is run directly.
# Write your code below ↓


def run_demo() -> None:
    print("run_demo() is running")


if __name__ == "__main__":
    run_demo()


# ===== Learn 3: top-level code and reusable definitions =====
# Definitions such as functions are useful to import. Unconditional print()
# calls at module level are side effects that happen during import.
def add_tax(price: float, rate: float = 0.1) -> float:
    return price * (1 + rate)


print(add_tax(100.0))

# ===== Big Exercise: design a reusable script =====
# Create a small script structure with:
#   1. A function load_message() -> str that returns a message.
#   2. A function main() -> None that prints the returned message.
#   3. An if __name__ == "__main__" guard that calls main().
# Do not call main() unconditionally outside the guard.
# Write your code below ↓


def load_message() -> str:
    return "Reusable module code"


def main() -> None:
    print(load_message())


if __name__ == "__main__":
    main()

# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   module_label: str = __name__
#   print(module_label)
#   # Direct execution should print __main__.
# Practice 2:
#   def run_demo() -> None:
#       print("This runs only in direct execution.")
#   if __name__ == "__main__":
#       run_demo()
# Big Exercise:
#   def load_message() -> str:
#       return "Reusable module code"
#   def main() -> None:
#       print(load_message())
#   if __name__ == "__main__":
#       main()
