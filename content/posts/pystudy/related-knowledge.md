## 元组

- 也拥有不可变的特性
- 也有切片语法，同list

```py
list_A = (1,2,3,4,5,'我是个字符串')

print(list_A[0:2]) # (1, 2)
print(list_A[3:]) # (4, 5, '我是个字符串')
print(list_A[:-1]) # (1, 2, 3, 4, 5), 该切片方式可以过滤掉最后一个元素， eg: 过滤掉最后一个多余的逗号

# 指定步长
print(list_A[::2]) # (1, 3, 5)

# 这里不是不是原地进行翻转，而是切片之后，导出的一个新的元组
print(list_A[::-1]) # ('我是个字符串', 5, 4, 3, 2, 1)
```

### 列表拥有增删改查，但元组只有查

- count
- index

```py
nums = (3, 6, 8, 9, 6, 6, 8, 6, 8, 6, 0, 6)

print(nums.count(6)) # 6

heros = ['蜘蛛侠', '英雄战士', '嘿哈五将']
print(heros.index('嘿哈五将')) # 2
```

### 拷贝、乘法、实现嵌套的元组

```py
s = (1,2,3)
t = (4,5,6)

print(s+t) # (1, 2, 3, 4, 5, 6)

print(s * 3) # (1, 2, 3, 1, 2, 3, 1, 2, 3)

w = s, t # 这里就是一个嵌套的元组
print(w) # ((1, 2, 3), (4, 5, 6))
```

### 元组同样是支持迭代的

```py
s = (1,2,3)
t = (4,5,6)
w = s, t

for e in s:
    print(e)
# 1
# 2
# 3

for e in w:
    for f in e:
        print(f)
# 1
# 2
# 3
# 4
# 5
# 6
```

### 元组使用推导式

```py
s = (1,2,3,4,5,6)

print([e*2 for e in s]) # [2, 4, 6, 8, 10, 12]
```

### 如何生成只有一个元素的元组?

```py
x = (520)

print(type(x)) # <class 'int'>

x1 = (520, )

print(type(x1)) # <class 'tuple'>
```

### 打包和解包

> 生成一个元组, 我们有时候也称之为**元组的打包**

```py
t = (666, 'hmyjy', 3.14)

x, y, z = t

# 解包操作
print(x, y, z) # 666 hmyjy 3.14

# 列表一样支持解包操作
l = [666, 'hmyjy', 3.14]

x, y, z = l

print(x, y, z) # 666 hmyjy 3.14

# 字符串一样支持解包操作
a, b, c, d, e = 'Hmyjy'

print(a) # H
```

### 特别注意!!!

- 但无论使用哪一种序列的解包, 赋值号左边的变量名数量, 必须跟右侧序列的元素数量一致


### 解包时，使用*

```py
a, b, *c = 'Hmyjy'

print(a, b, c) # H m ['y', 'j', 'y']
```

### python 有一个引以为傲的技能: 多重赋值

```py
s = [1,2,3]
t = [4,5,6]

w = (s,t)

print(w) # ([1, 2, 3], [4, 5, 6])

# 此时元组可修改
w[0][0] = 0

print("修改后的w值:", w) # ([0, 2, 3], [4, 5, 6])

# 是因为元组里的元素，指向的是一个可变的列表
```

## 字符串

### 判断一个整数是否为回文数

> 可使用切片，来快速实现这个功能， 待完善

### 字符串方法大合集


## 引用 和 拷贝 以及 深浅拷贝

```py
x = [1,2,3]
y = x # 将一个变量赋值给另一个变量

print(y is x) # True

x[1] = 1 # x 改变，y 也同时会被修改

print(x)
print(y) 
```
- 将一个变量赋值给另一个变量，其实就是将一个变量的引用，传递给另一个变量

- 将变量与数据进行挂钩, 这个行为呢，我们称为：**引用**

![引用](/assets/images/python/cite.png)

![引用2](/assets/images/python/cite-2.png)

### 如果想要得到2个独立的列表，就要用到拷贝

> 拷贝分为： 浅拷贝 和 深拷贝

- 浅拷贝，对一维列表，就相当于是深拷贝(处理一维列表是没有问题的)
- 但是对于多维列表，浅拷贝就不行，只能进行深拷贝


### 浅拷贝常用的方法

- `copy()`
- 使用切片语法
- `import copy` 中的`copy.copy()`

```py
x = [1,2,3]
y = x.copy()

# 或者使用切片语法

y1 = x[:]

x[1] = 66
print(y) # [1, 2, 3], x修改，y 并未被修改
```

- 不仅仅是变量的引用

![引用2](/assets/images/python/cite-3.png)


#### 对于嵌套列表，使用copy方法，修改其中的元素，其他元素也会被修改
```py
x = [[1,2,3], [4,5,6], [7,8,9]]
y = x.copy()

x[1][1] = 666 # 修改x, y 会被同步修改掉

print(x) # [[1, 2, 3], [4, 666, 6], [7, 8, 9]]
print(y) # [[1, 2, 3], [4, 666, 6], [7, 8, 9]]
```

**因为：浅拷贝只是拷贝了外层的对象**

![引用2](/assets/images/python/cite-3-1.png)

### 深拷贝

- 使用`deepcopy()`
- deepcopy 函数将原对象拷贝的同时，**也将对象中所有引用的子对象一并进行了拷贝**

![引用2](/assets/images/python/cite-3-2.png)

```py
import copy

x = [[1,2,3], [4,5,6], [7,8,9]]
y = copy.deepcopy(x)

x[1][1] = 666 # 修改x, y 不会被修改了

print(x) # [[1, 2, 3], [4, 666, 6], [7, 8, 9]]
print(y) # [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
```

## 序列

- 字符串、元组、list 都可以称为序列
- len() , sum()
- sorted() ：**返回的是一个全新的列表**，而原来的列表，不会改变。(列表里面呢，也有一个sort())
- reversed()

## 集合

- `无序`且`唯一`, 没有顺序、且唯一
- 唯一性，可用于**去重**的场景
- set 最多只接收一个参数

```py
s = ('')
s = set(('a', 'b', 'c')) # {'b', 'c', 'a'}
```

### fronzeset

- 冻结，可以变成**不可变**

## 函数

### 高阶用法

- eg: 将一个函数，作为参数传递

#### 闭包

- 函数内部可以访问外部函数的变量

```py
```

- global

### LEGB 规则

> 掌握了LEGB 规则，相当于掌握了：Python 变量的解析机制

- Local
- Enclosed
- Global
- Build In


### 装饰器


### 字符串常用方法整理

#### 常用汇总

- 大模型应用开发里，常用到的方法集合(使用频率非常高的方法)

1. strip()
2. format()
3. upper(): 是将所有的字母都变成大写


#### 字符串是不可变的对象

- 拥有不可变的特性，可以作为set 集合的键


#### 方法作用，含义解释

- find(sub[, start[, end]])
- rfind(sub[, start[, end]]) # 从右往左找

```py
x = "上海，靠近海边"

print(x.count("海")) # 2

print(x.find("海")) # 1

print(x.rfind("海")) # 5, 从右往左找
```


- index(sub[, start[, end]])
- rindex(sub[, start[, end]])


#### 替换相关方法

- replace(old, new, count=-1)
- expandtabs([tabsize=8]): 返回一个使用空格替换制表符的新字符串，如果没有指定 tabsize 参数，那么默认 1 个制表符 = 8 个空格

## 序列部分

## 列表、元组和字符串，有许多相似之处

1. 都可以通过索引获取每一个元素
2. 第一个元素的索引值都是0
3. 都可以通过切片的方法获取一个范围
4. 都有很多共同的运算符


### 首先是，高频使用的 **加号 和 乘号**

- 加号：序列的加法表示**两个序列进行拼接**
- 乘号：乘法表示将序列进行重复，也就是拷贝


### 列表、元组、字符串，相互转换

- list(): 将一个可迭代对象转换为列表
- tuple(), 
- str()

```py
list("Hmyjy")
list((1, 2, 3, 4, 5))
tuple("Hmyjy")
tuple([1,2,3,4,5])
str([1,2,3,4,5])

"""
['H', 'm', 'y', 'j', 'y']
[1, 2, 3, 4, 5]
('H', 'm', 'y', 'j', 'y')
(1, 2, 3, 4, 5)
[1, 2, 3, 4, 5]
"""
```

---
- 25-12-29
### 运算符

- is 和 is not, 运算符

- in 和 not in, 判断的则是包含问题, 是否包含在序列中

- not in, 用来检测序列中，是否**不包含**某个元素

### del 语句

x = "Hmyjy"
y = [1,2,3]

del x, y

#### 还可以用于删除**可变序列中的指定元素**

x = [1,2,3,4,5,6]

del x[1:4] # 它删除了，第二、第三、第四个元素

print(x) # [1,5,6]


---
global 语句

### 创建集合和字典，

- eg: 不可变的类型，才可以作为集合的键

可哈希, 不可变的类型(字符串、元组)、元组也是一个不可变的容器


- hash(object): 获取一个对象的哈希值
- 

---
```py
min()

max()

s = [1, 1, 2, 3, 5]
print(min(s)) # 1

t = "fishC"
max(t)

s = []
min(s)
min(s, default="不好意思，暂时不能找到最小值")

min(1, 2, 3, 0, 6)
max(1, 2, 3, 0, 6)

len(range(2 ** 100))

s = [1, 0, 0, 8, 6]
sum(s)
sum(s, start=100)

s = [1, 2, 3, 0, 6]
sorted(s)
```

---

### 相关知识点

> 斜杠语法

```py
# 如果直接都是位置参数
# 斜杠左边是不能支持关键字参数呢，必须传递位置参数
def abc(a, /, b, c):
    print(a, b, c)
```


关键字参数

那有没有那种限制只能使用关键字参数的语法呢

那就是利用星号: `*`
星号左侧既可以是未知参数，也可以是关键字参数

右侧的b和c就只能是关键字参数才不会报错

我们还有一个非常重要的收集参数

def myfunc(*args)
这个函数就拥有一个搜集参数，叫 args

应该是叫，收集参数，豆包确认下

def myfunc（*args）：
print（"有｛｝个參数。". format (len(args)))
print（"第2个参数是：｛｝".format（args［1］））

通过下标，我们就可以获取它的第二个参数

myfunc（"寒梦"，“不二如是“）
有2个参数。
第2个参数是：不二如是


def myfunc(*args):
print(args)
背后的原理是，用的元组
myfunc(1, 2，3，4，5）
（1，2,3,4,5） # 这个就是打印的 args

然后，元组具有打包和解包的能力嘛

这个函数是否可以同时返回多个值？

myfunc(1, 2, 3, 4, 5)
（1,2,3,4，5）
def myfunc():
return 1，2，3
# 返回多个值，Python 其实是利用元组进行了打包
myfunc()
（1,2，3）
看到了元组

那么能不能将拿到的返回值解包呢？

myfunc ()
（1，2，3）
x, y,z = myfunc()

函数参数，其实就是实现了打包的操作，将多个参数打包到一个元组里头。

def myfunc(*args):
 print(type(args)) #就是一个元组

myfunc(1, 2、3，4，5）
‹class 'tuple' › # type 输出的结果，类型就是个元组

如果在收集参数后面还需要指定其它参数，就应该使用关键字参数来指定后面的参数

否则，Python 就会把实参，纳入到收集参数中


def myfunc（*args, a, b）：
       print(args, a, b)

这个函数在调用的时候，

myfunc(1, 2, 3, 4,5）
TypeError: myfunc() missing 2 required keyword-only arguments:

我们把4和5分配给a和b

myfunc(1, 2, 3, a=4, b=5）
1,2,3 ，给它扔到 args这个收集参数里面去，就是都到了传递参数这里

def abc(a, *，b, c):       print(a, b, c)

abc(1, 2, 3)
TypeError: abc() takes 1 positional argument but  given 3

因为这个星号它事实上呢就是一个, 匿名的搜集参数
abc (1, b=2, c=3)

那么除了可以将多个参数打包为元组, 收集参数呢其实还可以将参数打包为字典






就是使用两个连续的星号
我们就必须要使用关键字参数了


字典的结构，由键值对组成的

那么它就会自动将这个关键字参数, 拆分为键值对，传递到这个kwargs 这个形参里面去了

```py
def myfunc(**kwargs):
    print (kwargs)

myfunc(a=1,b=2,c=3）
{'a': 1, 'b': 2,'c': 3}

def myfunc(a, *b, **c):
    print(a, b, c)  # 打印结果，看看这种收集参数，打印的值，进而分析原理

# 通过位置参数传入一个1给到a，其他的给到这个字典形式的收集参数

myfunc(1, 2, 3, 4, x=5, y=6) # 1 (2, 3, 4) {'x': 5, 'y': 6}

# 打印结果如下，
# 1 (2, 3, 4) {'x': 5, 'y': 6} # 很重要‼️超级重要‼️
```
- **这是同时使用一个星号和两个星号作为收集参数的情况**

1. 字符串的`format`方法，它就是**同时拥有两种收集参数**的方法
2. Python 快速查文档办法，去公司也找一找，Python 查基础的文档地址，跟jquery那种的
3. help(str.format)

```Text
Help on method_descriptor:

format(self, /, *args, **kwargs) unbound builtins.str method
    Return a formatted version of the string, using substitutions from args and kwargs.
    The substitutions are identified by braces ('{' and '}').
```
4. 就是元组形式的收集参数
5. 字典形式的收集参数, (help(str.format) 返回的信息里，****kwargs**就是：字典形式的收集参数)


## Python 快速查API 方法`help()`

> 使用help() 查某个函数的定义和描述, 很好用，尤其是看有哪些形参(位置参数、关键字参数、收集参数等)

- help(abs)

```Text
# 内置函数abs在模块builtins中的帮助文档：
Help on built-in function abs in module builtins:

abs(x, /)
    Return the absolute value of the argument.
```

- help(sum)

```Text
Help on built-in function sum in module builtins:

sum(iterable, /, start=0)
    Return the sum of a 'start' value (default: 0) plus an iterable of numbers

    When the iterable is empty, return the start value.
    This function is intended specifically for use with numeric values and may
    reject non-numeric types.
```

```py
# start：可选参数，默认值为 0，表示求和的「初始值」。
# sum([1,2,3], start=1)

print(sum([1,2,3], start=1)) # 7

print(sum([1,2,3])) # 6
```

### abs 和 sum 这2个内置函数，里面的 /

`/`是「仅限位置参数」分隔符；它必须传递位置参数, **不能使用关键字参数传参，只能使用位置参数去传递**。

#### 一、`/`的核心含义
`/` 在Python函数参数列表中是 **仅限位置参数（positional-only parameters）的分隔符**。它的作用是明确划分参数类型：**位于`/`左侧的所有参数，都只能通过「位置」传递，不能通过「关键字」传递**；而位于`/`右侧的参数（如果有），则可以选择位置传递或关键字传递（除非还有`*`分隔符限制关键字参数）。


- 参数`x`位于`/`左侧，这意味着调用`abs()`函数时，**只能通过位置传递参数`x`，绝对不能使用关键字参数的形式传递`x`**。

- 实际调用示例：
  ```python
  # 合法：通过位置传递参数（唯一允许的方式）
  print(abs(-10))  # 输出：10
  print(abs(3.14)) # 输出：3.14

  # 非法：尝试通过关键字传递x（会抛出语法错误/类型错误）
  print(abs(x=-10))  # 报错：TypeError: abs() takes no keyword arguments
  ```

Python引入`/`这个语法，主要是为了：
    - **让函数开发者可以「锁定」某些核心参数的传递方式**，避免后续函数版本迭代时，**因参数名修改而破坏用户的代码兼容性**；
    - 对于内置函数（如`abs`、`len`等），可以简化参数处理逻辑，提升执行效率，同时保持API的简洁性。

1.  扩展示例（帮助理解`/`的分隔作用）：
    假如自定义一个带`/`的函数：
    ```python
    def func(a, b, /, c, d):
        print(a, b, c, d)

    # 合法调用
    func(1, 2, 3, 4)          # 全部位置传递（a=1,b=2,c=3,d=4）
    func(1, 2, c=3, d=4)      # a、b位置传递，c、d关键字传递
    func(1, 2, d=4, c=3)      # a、b位置传递，c、d关键字传递（顺序可换）

    # 非法调用（a、b不能关键字传递）
    func(a=1, b=2, 3, 4)      # 语法错误
    func(1, b=2, c=3, d=4)    # 报错：TypeError: func() got some positional-only arguments passed as keyword arguments: 'b'
    ```

#### 总结
1.  `abs(x, /)`中的`/`是「仅限位置参数」分隔符；
2.  参数`x`只能通过位置传递，不能用`x=xxx`的关键字形式传递；
3.  该语法用于锁定参数传递方式，提升兼容性或执行效率。



## 待整理

lambda表达式-函数部分，视频开头部分，回顾了之前学的知识点，整理起来
