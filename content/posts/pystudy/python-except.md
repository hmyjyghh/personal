## python 中的异常

- python 内置异常的种类有很多

### 基本语法

![python exception](/assets/images/python/exception/try-except.jpg)

> 处理异常，不是等代码报错，再来修改代码，而是提前捕获错误

#### 没有捕获异常时，会直接报错

```py
print(1 / 0) # 会直接抛出一段红色的输出
# Traceback (most recent call last):
#   File "", line 1, in <module>
#     print(1 / 0)
#           ~~^~~
# ZeroDivisionError: division by zero
try:
    1 / 0
except:
    print('哎呀，报错了~') # 用了捕获之后，就会被拦截，不再抛出红色的报错信息
```

### try-except

```py
try:
    1 / 0
except:
    print('哎呀，报错了~')

# 指定单个具体的异常(精准定位具体的异常错误)
try:
    1 / 0
except ZeroDivisionError:
    print('哎呀，报错了~')

# 如果出现异常的原因，不是因为ZeroDivisionError, 则依然不会拦截, 那么依然会直接抛出一段红色的输出
try:
    "I Love" + 520
except ZeroDivisionError:
    print('哎呀，报错了~') # TypeError: can only concatenate str (not "int") to str

# 还可以加上可选的 as e:

try:
    1 / 0
except ZeroDivisionError as e:
    print('哎呀，报错了~', e) # 哎呀，报错了~ division by zero


# 当不确定这段代码，到底会抛出哪种异常时, 可以指定多个具体的异常，使用元组的形式给包裹起来
# 但凡是try语句中检测到包含这三个异常中的任意一个, 都会执行pass语句(直接忽略跳过)
try:
    1 / 0
    "I Love" + 520
except (ZeroDivisionError, ValueError, TypeError):
    # print('哎呀，报错了~')
    pass

# 也可以单独处理不同的异常, 使用多个except语句就可以了
try:
    1 / 0
    520 + "fishC"
except ZeroDivisionError:
    print("除数不能为0！")
except ValueError:
    print("值不正确。")
except TypeError:
    print("类型不正确。")

# 除数不能为0！
```

### try-except-else

```py
try:
    1 / 1
except:
    print('哎呀，报错了~')
else:
    print('竟然没有报错~')
```

### try-except-finally

> finally 函数体里的代码，不管是否异常，都会执行，

1. 用于一些收尾工作，比如，操作完成后，eg: 关闭文件

```py
# 示例一
try:
    f = open("hm.txt", "w")
except:
    print("error~")
finally:
    f.close() # 无论try 语句中，是否存在异常，文件都能够正确地被关闭。

# 跟 with 上下文管理器，是一样的。使用 with 语句更安全（自动关闭文件）

# 示例二
try:
    1 / 1
except:
    print('哎呀，报错了~')
finally:
    print('不管是否报错，都会执行')
```

### 异常处理的语法

![python exception](/assets/images/python/exception/try-basic.png)

- 或者是

![python exception](/assets/images/python/exception/try-basic-2.png)

- 这个方括号包裹的内容呢代表是可选的
- 星号表示是：可以是零个或者是多个

### 异常的嵌套

```py
try:
    try:
        520 + "Hmyjy"
    except:
        print("内部异常！")
    1 / 0
except:
    print("外部异常！")
finally:
    print("收尾工作~")
# 内部异常！
# 外部异常！
# 收尾工作~

# 先执行内部异常，再执行外部异常，再最终走：收尾工作
```
- 如果外部异常，抛出了，则走不到内部异常，程序就结束了，(内部异常，直接就被跳过了)

```py
try:
    1 / 0
    try:
        520 + "Hmyjy"
    except:
        print("内部异常！")
except:
    print("外部异常！")
finally:
    print("收尾工作~")
# 外部异常！
# 收尾工作~
```

### raise语句

> raise 直接加上一个异常语句

```py
raise ValueError("值不正确。")

# ValueError: 值不正确。 # 直接抛出了一个"值不正确"的这个valueError的异常


try:
    1 / 0
except:
    raise ValueError("这样可不行")


try:
    1 / 0
except:
    raise ValueError("这样可不行")

# 其实是一个：ZeroDivisionError: division by zero 异常
# 但是我们手动抛出了ValueError, 会被python 监测到
# python 会识破：这个ZeroDivisionError被替换成了这个ValueError的异常
```

#### 异常链

> raise + from

```py
raise ValueError("这样可不行") from ZeroDivisionError

# ZeroDivisionError

# The above exception was the direct cause of the following exception:

# Traceback (most recent call last):
#   File "", line 1, in <module>
#     raise ValueError("这样可不行") from ZeroDivisionError
# ValueError: 这样可不行

# 这个ValueError是来自于这个ZeroDivisionError这么一个形式的
```

### assert 语句

> `assert`语句只能引发一个叫做`AssertionError`的异常

- `assert`语句存在的意义，**通常是用于代码调试**
- `assert `语句在 Python 中最核心的作用就是**代码调试阶段**验证程序的假设和条件是否成立，它是开发者排查逻辑错误的重要工具。

```py
s = "Hmyjy"

# assert s == "Hmyjy"

assert s != "Hmyjy"

# AssertionError
```

- 相当于说，不用去写什么if语句，直接异常告诉你，这个跟你的预期是不一样的

#### assert 的典型使用场景（调试阶段）

```py
def sqrt(num):
    # 断言：输入必须是非负数，否则说明调用方传参错误
    assert num >= 0, f"计算平方根的参数不能为负数，当前值：{num}"
    return num **0.5

# 正常执行
print(sqrt(4))  # 输出：2.0

# 触发断言（调试时能快速定位问题）
print(sqrt(-1))  # 抛出 AssertionError: 计算平方根的参数不能为负数，当前值：-1
```

### 利用异常来实现goto

- eg: 跳出循环体
- 在多个嵌套循环的语句里边，一下就跳出循环体

```py
try:
    while True:
        while True:
            for i in range(10):
                if i > 3:
                    raise
                print(i)
            print("被跳过~")
        print("被跳过~")
except:
    print("到这儿来了~")
# 0
# 1
# 2
# 3
# 到这儿来了~
```

- 只要是在`try`里边触发的异常，都会跳到 `except` 里面来


### 异常合集

1. 常用异常可分为：语法错误（`SyntaxError`）、类型/值错误（`TypeError`/`ValueError`）、索引/键错误（`IndexError`/`KeyError`）、系统错误（`OSError` 子类）四大类。

### Python 内置异常体系
Python的内置异常都继承自最顶层的 `BaseException`，核心业务异常则继承自 `Exception`（这也是我们自定义异常时应该继承的基类）。下面按层级和用途分类整理了常用的内置异常：

#### 1. 基础异常类（顶层）
| 异常类 | 说明 |
|--------|------|
| `BaseException` | 所有异常的基类（不建议直接捕获/继承） |
| `Exception` | 所有非退出型异常的基类（自定义异常推荐继承此类） |
| `SystemExit` | 调用 `sys.exit()` 时触发（属于 `BaseException`，不属于 `Exception`） |
| `KeyboardInterrupt` | 用户按下 `Ctrl+C` 中断程序时触发 |

#### 2. 通用型异常
| 异常类 | 说明 | 示例 |
|--------|------|------|
| `AssertionError` | `assert` 断言失败 | `assert 1==2` → 触发 |
| `AttributeError` | 访问对象不存在的属性/方法 | `str.abc` → 触发 |
| `EOFError` | 输入流提前结束（如 `input()` 按 Ctrl+D） | `input()` 中强制结束输入 |
| `ImportError` | 导入模块/对象失败 | `import non_exist_module` → 触发 |
| `ModuleNotFoundError` | `ImportError` 的子类，模块不存在（Python3.6+） | 同上 |
| `IndexError` | 序列索引超出范围 | `[1,2][3]` → 触发 |
| `KeyError` | 字典/映射中不存在的键 | `{'a':1}['b']` → 触发 |
| `NameError` | 访问未定义的变量/名称 | `print(undefined_var)` → 触发 |
| `OSError` | 操作系统相关错误（子类众多） | 如文件不存在、权限不足 |
| `SyntaxError` | 语法错误（代码写得不符合Python规则） | `print(1` → 括号不闭合 |
| `IndentationError` | 缩进错误（`SyntaxError` 子类） | 混用空格和制表符缩进 |
| `TabError` | 缩进中Tab和空格混用（`IndentationError` 子类） | 同上 |
| `TypeError` | 类型不匹配 | `1 + '2'` → 触发 |
| `ValueError` | 值无效（类型正确但值不符合要求） | `int('abc')` → 触发 |
| `ZeroDivisionError` | 除以零 | `1/0` → 触发 |

#### 3. OSError 子类（系统相关）
| 异常类 | 说明 |
|--------|------|
| `FileNotFoundError` | 文件/目录不存在 |
| `PermissionError` | 权限不足 |
| `IsADirectoryError` | 预期文件但传入目录 |
| `NotADirectoryError` | 预期目录但传入文件 |
| `ConnectionError` | 网络连接相关错误基类 |
| `ConnectionRefusedError` | 连接被拒绝 |
| `ConnectionAbortedError` | 连接被中止 |
| `ConnectionResetError` | 连接被重置 |

#### 4. 警告类（Warn）
| 异常类 | 说明 |
|--------|------|
| `Warning` | 所有警告的基类 |
| `DeprecationWarning` | 功能已过时警告 |
| `SyntaxWarning` | 语法相关警告 |
| `UserWarning` | 用户自定义警告 |

#### 5. 其他常用异常
| 异常类 | 说明 |
|--------|------|
| `StopIteration` | 迭代器遍历完毕（next() 触发） |
| `RecursionError` | 递归深度超出限制（Python默认1000层） |
| `MemoryError` | 内存不足 |
| `UnboundLocalError` | 访问未绑定的局部变量 |
| `UnicodeError` | 编码/解码错误 |
| `TimeoutError` | 操作超时 |

### 实用示例：异常捕获与处理
```python
# 1. 捕获特定异常
try:
    result = 1 / 0
except ZeroDivisionError as e:
    print(f"错误类型：{type(e).__name__}，错误信息：{e}")  # 输出：ZeroDivisionError: division by zero

# 2. 捕获多个异常
try:
    lst = [1, 2]
    print(lst[3])
    print(1 + '2')
except (IndexError, TypeError) as e:
    print(f"捕获到异常：{e}")  # 先触发IndexError

# 3. 捕获所有业务异常（推荐）
try:
    with open("non_exist_file.txt", 'r') as f:
        pass
except Exception as e:
    print(f"通用异常捕获：{type(e).__name__} - {e}")  # 输出：FileNotFoundError

# 4. 自定义异常（继承Exception）
class MyCustomError(Exception):
    """自定义异常类"""
    def __init__(self, msg):
        self.msg = msg
    
    def __str__(self):
        return f"自定义异常：{self.msg}"

try:
    raise MyCustomError("用户输入不合法")
except MyCustomError as e:
    print(e)  # 输出：自定义异常：用户输入不合法
```
