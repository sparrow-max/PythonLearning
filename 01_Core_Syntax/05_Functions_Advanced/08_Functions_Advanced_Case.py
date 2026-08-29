r'''
==================================================
第 08 课：函数进阶：综合案例  |  Functions: Advanced Case Study
菜单对应：menu.md 第 70 课
==================================================

【本课说明】
综合使用高阶函数、默认参数、递归和容器处理嵌套数据。

【本课内容】
- 递归遍历嵌套列表
- 函数作为参数
- 数据清洗流程
- 断言验证结果

【如何使用本文件】
1. 运行本文件：uv run python 08_Functions_Advanced_Case.py
2. 依次阅读 Learn 区的注释，并运行示例代码观察输出
3. 在每个 Practice 的 Write your code below 下方写练习代码
4. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先判断当前元素是叶子还是子容器
- 递归函数必须返回可组合的结果
- 把遍历、转换、统计拆成小函数
'''

# ===== Learn 1: recursively flatten nested lists =====
def flatten(values):
    result = []
    for value in values:
        if isinstance(value, list):
            result.extend(flatten(value))
        else:
            result.append(value)
    return result

nested = [1, [2, [3, 4]], 5]
print(flatten(nested))            # [1, 2, 3, 4, 5]

# ===== Practice 1 =====
# Define recursive count_items(values) that counts all non-list values
# inside a nested list. Test it with [1, [2, [3, 4]], 5].
# Write your code below ↓


# ===== Learn 2: recursively sum nested numbers =====
def nested_sum(values):
    total = 0
    for value in values:
        if isinstance(value, list):
            total += nested_sum(value)
        else:
            total += value
    return total

print(nested_sum([1, [2, [3, 4]], 5]))

# A helper function can be passed into a general recursive processor.
def transform_nested(values, transform):
    result = []
    for value in values:
        if isinstance(value, list):
            result.append(transform_nested(value, transform))
        else:
            result.append(transform(value))
    return result

print(transform_nested([1, [2, 3]], lambda number: number * 10))

# ===== Practice 2 =====
# Define recursive nested_max(values) for a nested list of numbers.
# Return the largest leaf value from [[3, 8], [2, [10, 4]]].
# Write your code below ↓


# ===== Big Exercise: nested data pipeline =====
# Given data = [1, [2, [3, 4]], 5]:
#   1. Define flatten(values) or reuse the Learn function.
#   2. Define clean_numbers(values) that returns the flattened values
#      multiplied by 10 using a function passed as an argument.
#   3. Print the flattened list, its sum, and the transformed list.
#   4. Add assertions for the flattened list and its sum.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1:
#   def count_items(values):
#       count = 0
#       for value in values:
#           if isinstance(value, list):
#               count += count_items(value)
#           else:
#               count += 1
#       return count
#   print(count_items([1, [2, [3, 4]], 5]))
# Practice 2:
#   def nested_max(values):
#       leaves = []
#       for value in values:
#           if isinstance(value, list):
#               leaves.append(nested_max(value))
#           else:
#               leaves.append(value)
#       return max(leaves)
#   print(nested_max([[3, 8], [2, [10, 4]]]))
# Big Exercise:
#   data = [1, [2, [3, 4]], 5]
#   flat = flatten(data)
#   def clean_numbers(values, transform):
#       return transform_nested(values, transform)
#   transformed = clean_numbers(data, lambda number: number * 10)
#   print(flat)
#   print(sum(flat))
#   print(transformed)
#   assert flat == [1, 2, 3, 4, 5]
#   assert sum(flat) == 15
