r"""
==================================================
第 08 课：函数进阶：综合案例  |  Functions: Advanced Case Study
菜单对应：menu.md 第 70 课
==================================================

【本课说明】
综合使用高阶函数、默认参数、递归和容器处理嵌套数据。

面对嵌套列表时，不要把每一层单独写死。先统一一个规则：
- 当前元素是 list：递归处理这一层，并合并递归结果。
- 当前元素不是 list：它就是一个叶子值，直接处理。

这样，函数无论遇到多少层嵌套，都可以使用同一个函数处理。

【本课内容】
- 递归遍历嵌套列表
- base case 与递归分支
- 函数作为参数执行转换
- 数据清洗流程
- 用 assert 验证最终结果

【如何使用本文件】
1. 运行本文件：uv run python 08_Functions_Advanced_Case.py
2. 先画出数据的嵌套形状，再跟踪一次递归调用
3. 对每个递归函数分别检查“遇到列表”和“遇到叶子值”的行为
4. 观察函数如何返回结果，而不是只在内部 print
5. 独立完成 Big Exercise 后，再对照文件底部的 Reference Answers

【易错提醒】
- 先判断当前元素是叶子还是子容器
- 递归函数必须返回可组合的结果，不能只打印结果
- 每个分支都要向 base case 发展
- 把遍历、转换、统计拆成小函数
- assert 失败说明结果不符合预期，要先检查数据流再修改
"""


# ===== Learn 1: recursively flatten nested lists =====
# At every level, inspect one value: recurse for a list, append for a leaf.
# `extend()` merges the returned list; `append()` would incorrectly create
# an extra nested level.


def flatten(values):
    result = []
    for value in values:
        if isinstance(value, list):
            result.extend(flatten(value))
        else:
            result.append(value)
    return result


nested = [1, [2, [3, 4]], 5]
print(flatten(nested))  # [1, 2, 3, 4, 5]

# ===== Practice 1 =====
# Use 0 as the count for an empty list. For a child list, add its
# recursive count; for a leaf, add 1.
# Define recursive count_items(values) that counts all non-list values
# inside a nested list. Test it with [1, [2, [3, 4]], 5].
# Write your code below ↓


def count_items(values):
    count = 0
    for value in values:
        if isinstance(value, list):
            count += count_items(value)
        else:
            count += 1
    return count


print(count_items([1, [2, [3, 4]], 5]))


# ===== Learn 2: recursively sum nested numbers =====
# The recursive branch returns a subtotal for a child list. The leaf branch
# contributes one number. The parent adds both kinds of contributions.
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
# Build a collection of candidate leaf values. For a child list, get its
# recursive maximum; for a leaf, use the leaf itself. Return max(candidates).
# Define recursive nested_max(values) for a nested list of numbers.
# Return the largest leaf value from [[3, 8], [2, [10, 4]]].
# Write your code below ↓


def nested_max(values):
    leaves = []
    for value in values:
        if isinstance(value, list):
            leaves.append(nested_max(value))
        else:
            leaves.append(value)
    return max(leaves)


print(nested_max([[3, 8], [2, [10, 4]]]))

# ===== Big Exercise: nested data pipeline =====
# Given data = [1, [2, [3, 4]], 5]:
#   1. Reuse flatten(values) and save the result as flat.
#   2. Define clean_numbers(values, transform) that first flattens values,
#      then applies transform to every leaf and returns a flat list.
#   3. Print flat, its sum, and the transformed list.
#   4. Add assertions for the flattened list and its sum.
# Write your code below ↓

data = [1, [2, [3, 4]], 5]

flat = flatten(data)


def clean_numbers(values, transform):
    flat = flatten(values)
    new_flat = []
    for value in flat:
        new_flat.append(transform(value))
    return new_flat


transformed = clean_numbers(data, lambda number: number * 2)
print(transformed)
print(flat)
print(sum(flat))
assert flat == [1, 2, 3, 4, 5]
assert sum(flat) == 15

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
#       return [transform(number) for number in flatten(values)]
#   transformed = clean_numbers(data, lambda number: number * 10)
#   print(flat)
#   print(sum(flat))
#   print(transformed)
#   assert flat == [1, 2, 3, 4, 5]
#   assert sum(flat) == 15
