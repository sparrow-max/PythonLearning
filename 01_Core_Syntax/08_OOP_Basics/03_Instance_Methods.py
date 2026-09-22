r"""
==================================================
第 03 课：面向对象基础：实例方法  |  OOP: Instance Methods
菜单对应：menu.md 第 79 课
==================================================

【本课说明】
实例方法是定义在类中的函数，通常通过 `self` 访问或修改当前对象的状态。

调用 `account.deposit(50)` 时，Python 会把 `account` 自动作为第一个参数传给 `deposit(self, amount)`。因此 `self` 让同一份方法代码能够操作不同实例。

【本课内容】
- 实例方法和 `self`
- 方法如何读取实例属性
- 方法如何改变实例状态
- 返回值与对象状态的关系
- 让对象保护自己的规则

【如何使用本文件】
1. 运行本文件：uv run python 03_Instance_Methods.py
2. 跟踪每次方法调用前后对象属性的变化
3. 区分“方法返回的结果”和“对象被改变后的状态”
4. 在每个 Practice 的 Write your code below 下方完成练习
5. 独立完成 Big Exercise 后，再对照底部的 Reference Answers

【易错提醒】
- 实例方法定义时要写 `self`，调用时不要手动传 `self`
- 修改 `self.balance` 才会改变该账户对象的状态
- 方法应该检查自己的不变量，例如余额不能变成负数
- 不要把本应属于对象的状态放到全局变量中
"""


# ===== Learn 1: methods use self =====
class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True


account = BankAccount("Alice", 100.0)
print(account.deposit(25.0))
print(account.withdraw(50.0))
print(account.balance)

# ===== Practice 1 =====
# Define a Temperature class with celsius: float.
# Add to_fahrenheit() -> float that returns celsius * 9 / 5 + 32.
# Create Temperature(20.0) and print the conversion.
# Write your code below ↓


# ===== Learn 2: methods can return different kinds of results =====
print(account.withdraw(1000.0))  # False; the object protects its balance
print(account.balance)

# A method can return a value without changing state, or change state and
# return a confirmation/result. Decide which contract each method needs.

# ===== Practice 2 =====
# Add a describe() -> str method to your Temperature class.
# Return a sentence containing the Celsius and Fahrenheit values.
# Call it and print the returned sentence.
# Write your code below ↓


# ===== Learn 3: each instance receives its own self =====
second_account = BankAccount("Bob", 20.0)
account.deposit(10.0)
print(account.owner, account.balance)
print(second_account.owner, second_account.balance)

# ===== Big Exercise: shopping cart object =====
# Define a ShoppingCart class with an instance attribute items: list[str].
# Add methods:
#   - add_item(item: str) -> None
#   - remove_item(item: str) -> bool
#   - summary() -> str
# Create a cart, add two items, remove one, and print the summary.
# The remove method should return False when the item is absent.
# Write your code below ↓


# ===== Reference Answers (try first, then compare) =====
# Practice 1 and 2:
#   class Temperature:
#       def __init__(self, celsius: float) -> None:
#           self.celsius = celsius
#       def to_fahrenheit(self) -> float:
#           return self.celsius * 9 / 5 + 32
#       def describe(self) -> str:
#           return f"{self.celsius}C = {self.to_fahrenheit()}F"
#   temperature = Temperature(20.0)
#   print(temperature.to_fahrenheit())
#   print(temperature.describe())
# Big Exercise:
#   class ShoppingCart:
#       def __init__(self) -> None:
#           self.items: list[str] = []
#       def add_item(self, item: str) -> None:
#           self.items.append(item)
#       def remove_item(self, item: str) -> bool:
#           if item not in self.items:
#               return False
#           self.items.remove(item)
#           return True
#       def summary(self) -> str:
#           return ", ".join(self.items)
#   cart = ShoppingCart()
#   cart.add_item("Pen")
#   cart.add_item("Book")
#   cart.remove_item("Pen")
#   print(cart.summary())
