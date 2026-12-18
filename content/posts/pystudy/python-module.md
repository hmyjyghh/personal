## Python 项目
### 模块的概念

> Python 最迷人的地方, 不需要重复造轮子

1. eg: 抓取今天股票的数据，并保存到Excel 表格中

- 首先要考虑，实现这些功能，都要用到哪些模块的组合
- 实现各种功能需要的第三方模块PyPi上面都有

#### 需求拆解

1. 爬虫需要用到哪个模块，
2. 读取Excel 需要用到哪个模块
3. 然后找到对应模块的开发文档

### python 中导入模块的3种方式

```Text
1. import 模块名称
2. from 模块名称 import 对象名称
3. import模块名称 as 关联名称
```

- 注意命名冲突的问题
- 不要跟Python的内置函数或者关键字同名

> eg: 生成随机数，引入的random 模块: import random

- 两个模块之间，都有相同名字的对象
- 而且都使用，`from 模块名称 import 对象名称` 方式导入

1. 后导入的模块方法，会覆盖较早导入的模块中的方法
2. 所以使用`from import` 这种方式，一定要注意名字冲突的问题

#### 示例

```py
# 同目录下，有hello.py 和 call_hello.py 2个文件

# hello.py
def say_hello():
    print("hello ~")

def say_hi():
    print("hi ~")

# call_hello.py 中，导入hello 模块

# import 导入
import hello

# from 形式导入
from hello import say_hello, say_hi

# 如果要导入hello 模块中的所有方法，则可以简写为
# 但是注意！！！
# 这种方式要注意命名冲突的问题，比如在hello.py 文件里，自定义了个int()，
# 就会把python 内置的int() 函数给覆盖掉，名称覆盖
from hello import *
```

- 还有就是两个模块之间，**拥有相同名字的对象**
- 然后呢，这两个模块我们都使用了`from 模块名称 import */对象名称` 形式导入
- 那么后导入的模块方法，会覆盖较早导入的模块中的方法


#### 第3种导入形式

1. `import模块名称 as 关联名称`,

- 适用于，当模块名称比较长的时候，就很好用了

### 模块导入过程

> 模块在导入的过程中，是会从头到尾执行一遍导入模块中的所有语句的

```py
# tc.py
"""摄氏度 -> 华氏度"""
def c2f(c):
    f = c * 1.8 + 32
    return f

"""华氏度 -> 摄氏度"""
def f2c(f):
    c = (f - 32) / 1.8
    return c

"""测试"""
print(f"测试，0 摄氏度 = {c2f(0):.2f} 华氏度")
print(f"测试，0 华氏度 = {f2c(0):.2f} 摄氏度")

# tcTest.py 文件中，导入tc
import tc

print(f"32 摄氏度等于 {tc.c2f(32):.2f} 华氏度")
print(f"99 华氏度等于 {tc.f2c(99):.2f} 摄氏度")
```

- 上述代码会出现，tcTest.py 文件中的打印语句，和 tc 模块中的打印语句，会都执行
- 那如何解决呢

```py
# 就是使用 `if __name__ == "__main__":`
# eg: 要导入demo.py 文件，则要在demo 文件里，加入`if __name__ == "__main__":`
if __name__ == "__main__":
```

1. 因为当一个模块被作为脚本独立执行的时候，它的`name`属性就会被赋值为`"main"`
2. 因此，只要在模块执行代码之前，判断`__name__ == "__main__":`，就可以解决问题
3. 当这个文件是作为模块，被导入的时候，是不会执行`if __name__ == "__main__":` 这个里面的代码的
4. 作为模块被导入的时候，`name` 的名称是模块的名称，比如`import demo`, name 的值就是 `demo`

---

### 遏制`from ... import *`的附加伤害

- 在模块中，使用`__all__` 属性， 我们就可以指定`from ... import *`所能导入的内容了

```py
# 定义使用*导入时要包含的内容
__all__ = ['add', 'sub']


```

- 通过`__all__` 属性，我们仅允许变量x和这个函数say_hello, 可以使用`from ... import *` 进行导入
- 但是通过`import hello as h` 形式导入，还是可以访问到除add、sub 之外的函数或者变量
- 这就是`__all__` 属性起到的一个遏制的作用


> `__all__`属性还可以作用于包

1. 一个包`FC`，也就是一个文件夹, 名称叫`FC`，文件夹下面，有`__init__.py` 文件, 这个文件先留空
2. 这个文件夹下面，有3个文件，此时，我们在一个文件里，导入这个包，

```py
from FC import *

print(dir())
```

#### 总结

- 对于模块来说, 如果没有定义`__all__`属性, 那么`from ... import *`的语法将导入模块中的所有东西;
- 对于包来说, 如果没有定义`__all__`, 那么`from ... import *`的语法则不导入包里面的任何模块。



### 包(也就是package)

> 它允许我们通过点(.)号将源文件组织成多个分级的形式

- 在实际开发中，一个大型的项目常常会涉及到非常多的源代码文件


1. 创建一个文件夹，在这个文件夹下, 创建一个`__init__.py` 文件
2. `__init__.py` 文件的核心作用是**将一个普通的文件夹标记为 Python 的包（Package）**

### `__init__.py`文件的作用

- Python 项目中，任意文件夹下的`__init__.py`文件具体起到什么作用

### `__init__.py` 的核心作用

简单来说，`__init__.py` 文件的核心作用是**将一个普通的文件夹标记为Python的包（Package）**，并可以对包的导入行为进行定制。下面分点详细说明：

#### 1. 标记文件夹为Python包（最基础作用）
在Python 3.3之前，一个文件夹必须包含`__init__.py`文件，才会被Python解释器识别为**包**（而非普通文件夹）。
- 如果没有这个文件：你无法通过`import 文件夹名`的方式导入该文件夹下的模块。
- 如果有这个文件：该文件夹就成为一个可导入的包，你可以通过`import 包名.模块名`的方式使用其中的代码。

```py
# eg: hello.py 中，导入 import TC.tc

# hello.py
import TC.tc

def printValue():
    print(TC.tc.x, TC.tc.y)

printValue()

# TC 目录下的 tc.py 文件中，打印语句
# 打印语句写在`if __name__ == "__main__":` 中
```

> 很重要的技术点

- **定义`__all__`变量**：指定`from 包名 import *`时要导入的内容，避免导入无关内容。

```py
# 定义使用*导入时要包含的内容
__all__ = ['add', 'sub']

# 从子模块utils中导入add函数，暴露到包的顶层
from .utils import add

# 此时使用者可以直接：

import my_package2
print(my_package2.add(1,2))  # 输出3，无需写 my_package2.utils.add
```

- 在`__init__.py`文件中，直接导入模块

```py
# 1. __init__.py, 直接导入模块：__init__.py

# 2. hello.py, 直接导入TC 这个模块就好
import TC
```

1. 因为导入这个包，它就会调用这个包下面的`__init__.py`的这个构造文件
2. `__init__.py`这个构造文件, 它会导入里面的模块

```py
# 直接导入TC 这个包就好，因为这个包已经在`__init__.py`的这个构造文件，引入了Tc.tc
import TC

# 直接使用即可
TC.tc.printValue()
```

**其他示例**：
假设项目结构如下：
```
my_package/          # 普通文件夹（无__init__.py）
    utils.py         # 包含函数 def add(a,b): return a+b

my_package2/         # Python包（有__init__.py）
    __init__.py
    utils.py         # 包含函数 def add(a,b): return a+b
```
- 尝试导入`my_package`：`import my_package.utils` → **报错**（因为不是Python包）。
- 尝试导入`my_package2`：`import my_package2.utils` → **成功**（因为`__init__.py`标记了这是包）。


#### 2. 控制包的导入行为（最常用扩展作用）
`__init__.py` 本身是一个可执行的Python文件，可以写任意Python代码，核心用于定制包的导入逻辑：
- **简化导入路径**：将子模块的内容暴露到包的顶层，让使用者无需写深层导入路径。
- **定义`__all__`变量**：指定`from 包名 import *`时要导入的内容，避免导入无关内容。
- **初始化包的资源**：比如加载配置、初始化数据库连接、定义包级别的常量/函数等。

**示例1：简化导入**
`my_package2/__init__.py` 内容：
```python
# 从子模块utils中导入add函数，暴露到包的顶层
from .utils import add
```
此时使用者可以直接：
```python
import my_package2
print(my_package2.add(1,2))  # 输出3，无需写 my_package2.utils.add
```

**示例2：定义`__all__`**
`my_package2/__init__.py` 内容：
```python
# 定义使用*导入时要包含的内容
__all__ = ['add', 'sub']

from .utils import add, sub
from .tools import internal_func  # 不希望被*导入的内部函数
```
此时使用者执行：
```python
from my_package2 import *
print(add(1,2))  # 正常使用
print(sub(3,1))  # 正常使用
print(internal_func())  # 报错（未被导入）
```

#### 3. 初始化包的层级和命名空间
`__init__.py` 可以定义包级别的变量、函数或类，作为整个包的公共接口：
```python
# my_package2/__init__.py
VERSION = "1.0.0"  # 包的版本号，所有子模块都能访问

def package_info():
    return f"这是my_package2包，版本：{VERSION}"
```

子模块`utils.py`中可以这样用：
```python
# my_package2/utils.py
from . import VERSION, package_info

print(VERSION)  # 输出1.0.0
print(package_info())  # 输出包信息
```

#### 总结
1. **基础标记**：`__init__.py` 是将文件夹识别为Python包的核心文件（兼容所有Python版本）。
2. **定制导入**：通过`__all__`或直接导入，简化使用者的导入路径，控制导出内容。
3. **包级初始化**：定义包的公共常量、函数，统一管理包的初始化逻辑，提升代码可读性和易用性。

简单来说，`__init__.py` 是Python包的“入口文件”，既决定了文件夹能否被当作包使用，也决定了包被导入时的行为和对外暴露的接口。


### `from .storage import Storage` 里的 `from .`

- 这是理解Python相对导入规则的关键。

#### `from .` 的核心含义
`from .` 中的 `.` 是Python中**相对导入**的语法，表示“当前包目录”，`from .storage import Storage` 就是从**当前包**下的 `storage.py`（或 `storage` 子包）中导入 `Storage` 类/对象。


#### 1. 先明确“当前包”的概念
假设你的项目结构如下（已标记为Python包）：
```
my_project/
    my_package/          # 这是一个Python包（有__init__.py）
        __init__.py
        storage.py       # 里面定义了 class Storage: ...
        main.py          # 里面写了 from .storage import Storage
```
当你在 `main.py` 中写 `from .storage import Storage` 时：
- `.` 就代表 `main.py` 所在的 `my_package` 这个包（当前包）；
- 整行代码的意思是：从**当前包（my_package）** 下的 `storage` 模块中导入 `Storage`。

#### 2. 相对导入的层级语法（扩展理解）
Python的相对导入支持多级层级，通过 `.` 的数量区分：
| 语法   | 含义                     | 示例（基于上面的结构）                |
|--------|--------------------------|---------------------------------------|
| `.`    | 当前包（同级目录）       | `from .storage import Storage`        |
| `..`   | 上级包（父级目录）       | `from ..utils import helper`          |
| `...`  | 上上级包（祖父级目录）   | `from ...core import BaseClass`       |

**补充示例**：如果有更深的层级：
```
my_project/
    my_package/
        __init__.py
        storage.py
        sub_package/       # 子包
            __init__.py
            handler.py     # 想导入上级的Storage
```
在 `handler.py` 中可以写：
```python
# sub_package/handler.py
from ..storage import Storage  # .. 代表上级的my_package
```

#### 3. 相对导入 vs 绝对导入（对比理解）
为了突出 `from .` 的优势，我们对比两种导入方式：
- **相对导入**（用 `.`）：`from .storage import Storage`
  优点：不依赖包的绝对路径，即使包名从 `my_package` 改成 `new_package`，代码也无需修改，灵活性高。
- **绝对导入**（写全路径）：`from my_package.storage import Storage`
  缺点：强依赖包的绝对名称，包名修改时所有相关导入都要改。

> 注意：相对导入**只能在包内部使用**，**不能在作为脚本直接运行的文件中使用**（比如直接 `python main.py` 会报错），因为直接运行时文件不会被识别为包的一部分。

#### 4. 常见使用场景
`from .` 最常用在：
- 包的 `__init__.py` 中：比如你之前问的，在 `__init__.py` 中写 `from .storage import Storage`，将 `Storage` 暴露到包的顶层；
- 包内模块之间的互相引用：比如 `main.py` 引用同包的 `storage.py`，子包引用上级包的模块。

#### 总结
1. `from .` 中的 `.` 是Python**相对导入**的语法，代表“当前包所在的目录”；
2. `from .storage import Storage` 就是从当前包的 `storage` 模块中导入 `Storage`，属于包内的相对引用；
3. 相对导入（`.`/`..`）的优势是解耦包名，让包内代码的导入逻辑不依赖包的绝对路径，更易维护。

简单来说，`from .` 就是包内模块之间“找邻居”的方式，不用记全路径，只需要按相对位置找即可。


#### 示例

1. `from .`（同级导入）

```py
# core/handler.py
# 假设 core 下有个 tools.py 文件，定义了 Tool 类
from .tools import Tool  # . 代表 core 包（当前包）


# 示例 2：from ..（上级导入）
# core/handler.py
from ..storage import Storage  # .. 代表 my_package 包（上级包）

# 导入子模块 / 子包

# my_package/__init__.py
from .utils.common import helper  # .utils 代表当前包下的 utils 子包
```


### 如何将程序发布到PyPI

- 一个可以发布的包，结构

```Text
project/                 # 项目的主目录
├── LICENSE              # 开源许可证
├── pyproject.toml       # 指定安装环境
├── README.md            # 项目的介绍
├── src/
│   └── img_compress/    # 源代码主目录
│       ├── __init__.py  # 包的初始化文件
│       └── compress.py  # 源代码
└── tests/               # 测试文件夹（可以为空）
```







