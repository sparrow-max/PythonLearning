# 第 07 章：模块与包

本章通过可运行的导入关系学习模块和包，不只停留在语法示例。

## 文件结构

- `01_Module_Introduction.py`：模块、命名空间和 `__name__ == "__main__"`
- `02_Importing_Modules.py`：导入标准库模块的不同写法
- `03_Custom_Modules.py`：导入同目录下的自定义模块
- `04_Packages.py`：导入 `study_tools` 包及其子模块
- `number_tools.py`、`text_tools.py`：第 75 课使用的自定义模块
- `study_tools/`：第 76 课使用的真实 Python 包

## 运行方式

请从项目根目录运行，例如：

```bash
uv run python 01_Core_Syntax/07_Modules/03_Custom_Modules.py
uv run python 01_Core_Syntax/07_Modules/04_Packages.py
```

运行脚本时，脚本所在目录会参与模块查找，所以示例可以导入同目录模块和包。不要把支持模块复制到别处，否则导入路径示例可能失效。

每个编号教程都包含 Learn、Practice、Big Exercise 和 Reference Answers；支持导入的模块与包本身主要提供可复用代码。
