# 第 08 章：面向对象基础

本章从对象、类、实例方法和属性开始，最后用一个教务系统案例串联所学内容。

## 教程顺序

- `01_OOP_Overview.py`：对象、类和面向对象思维
- `02_Classes_and_Objects.py`：定义类、创建实例
- `03_Instance_Methods.py`：`self`、实例方法和对象状态
- `04_Magic_Methods.py`：`__str__`、`__repr__`、`__len__`、`__eq__`
- `05_Instance_and_Class_Attributes.py`：实例属性与类属性
- `06_Student_System_Preparation.py`：教务系统数据模型和职责划分
- `07_Student_System_Add.py`：添加学生信息
- `08_Student_System_CRUD.py`：修改、删除和查询
- `09_Student_System_Run_Test.py`：集成运行与断言测试

`school_system.py` 是后四课共同使用的支持模块。它提供 `Student` 和 `School`，让每一课都能从真实对象状态出发，而不是重复复制类定义。

## 运行方式

从项目根目录运行编号教程：

```bash
uv run python 01_Core_Syntax/08_OOP_Basics/06_Student_System_Preparation.py
uv run python 01_Core_Syntax/08_OOP_Basics/09_Student_System_Run_Test.py
```

每个编号教程都有 Learn、Practice、Big Exercise 和 Reference Answers。先理解对象状态如何变化，再完成练习。
