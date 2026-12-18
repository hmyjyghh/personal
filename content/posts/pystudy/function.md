## 函数相关

## 位置参数
- 按形参位置, 传入实参

### 位置参数问题

```py
def myfunc(s="苹果", vt, o="寒梦"):
    return "".join((o, vt, s))

# vt 的位置，报错信息(会有红色波浪线)：Non-default argument follows default argument
# 非默认参数出现在默认参数之后
```

Python 有明确的函数参数定义规则：**默认参数**（带=赋值的参数，如s="苹果"、o="寒梦"）**必须位于非默认参数**（不带=赋值的参数，如vt）**之后**。

#### 两种修改方式

- 方案 1：调整参数顺序（推荐，不改变函数使用逻辑）

```py
# 调整后：非默认参数vt放在默认参数s、o之前
def myfunc(vt, s="苹果", o="寒梦"):
    return "".join((o, vt, s))

# 测试使用（正常运行）
result = myfunc("吃")
print(result)  # 输出：寒梦吃苹果
```

- 方案 2：给vt也设置默认值（适用于需要保留原有参数顺序的场景）

```py
# 给vt添加默认值，所有参数均为默认参数，顺序可保留
def myfunc(s="苹果", vt="喜欢", o="寒梦"):
    return "".join((o, vt, s))

# 测试使用（正常运行）
result1 = myfunc()  # 使用所有默认值
result2 = myfunc("香蕉", "吃")  # 自定义s和vt
print(result1)  # 输出：寒梦喜欢苹果
print(result2)  # 输出：寒梦吃香蕉
```

## 斜杠语法
- 斜杠左边是不能支持关键字参数的，必须传递位置参数

## 关键字参数

> 关键字参数，就是在赋值的时候，把这个形参的名字给写上去

```py
def myFunc(s, vt, o):
    return "".join((o, vt, s))

print(myFunc('我', '喜欢', '学习')) # 学习喜欢我

print(myFunc('学习', '喜欢', '我')) # 我喜欢学习

print(myFunc(s='学习', vt='喜欢', o='我')) # 我喜欢学习
```

> 限制只能使用**关键字参数**的语法

- 那就是利用`*`, 星号左侧既可以是未知参数, 也可以是关键字参数, 右侧的b和c就只能是关键字参数才不会报错

- 我们还有一个非常重要的收集参数

```py
def myfunc(*args)
这个函数就拥有一个收集参数, 叫 `args`

def myfunc(*args)：
print("有｛｝个參数。". format (len(args)))
print("第2个参数是：｛｝".format(args［1］))

通过下标, 我们就可以获取它的第二个参数

myfunc("寒梦", "不二如是")
有2个参数。
第2个参数是：不二如是
```

```py
def myfunc(*args):
    print(args) # 背后的原理是, 用的元组
myfunc(1, 2, 3, 4, 5)
# (1, 2, 3, 4, 5) # 这个就是打印的 args

# 然后, 元组具有打包和解包的能力

# 这个函数是否可以同时返回多个值？

myfunc(1, 2, 3, 4, 5) #  # (1,2,3,4,5)
def myfunc():
    return 1, 2, 3
# 返回多个值, Python 其实是利用元组进行了打包
myfunc() # (1,2,3)
# 看到了元组
```

- 那么能不能将拿到的返回值解包呢？

```py
myfunc() # (1,2,3)
x, y, z = myfunc()
```

> 函数参数, 其实就是实现了打包的操作, 将多个参数打包到一个元组里头。

```py
def myfunc(*args):
    print(type(args)) # 就是一个元组

myfunc(1, 2, 3, 4, 5) # <class 'tuple'> # type 输出的结果, 类型就是个元组

# 如果在收集参数后面还需要指定其它参数, 就应该使用关键字参数来指定后面的参数
# 否则, Python 就会把实参, 纳入到收集参数中
```

```py
def myfunc(*args, a, b)：
    print(args, a, b)

# 这个函数在调用的时候, 

myfunc(1, 2, 3, 4, 5) # TypeError: myfunc() missing 2 required keyword-only arguments:

# 我们把4和5分配给a和b, 1,2,3 , 给它扔到 args这个收集参数里面去, 就是都到了传递参数这里
myfunc(1, 2, 3, a=4, b=5)
```

```py
def abc(a, *, b, c):
    print(a, b, c)

abc(1, 2, 3) # TypeError: abc() takes 1 positional argument but  given 3

# 因为这个星号它事实上呢就是一个, 匿名的收集参数
abc(1, b=2, c=3) # 1 2 3

# 那么除了可以将多个参数打包为元组, 收集参数呢其实还可以将参数打包为字典
```

### 使用两个连续的星号

- 必须要使用关键字参数了

**位置参数必须在关键字参数之前**

```py
def myFunc(s, vt, o):
    return "".join((o, vt, s))

print(myFunc(s='学习', '喜欢', '我')) # SyntaxError: positional argument follows keyword argument
```

### 默认参数

> python 是允许函数的参数在定义的时候就指定默认值的

```py
def myFunc(s, vt, o='Hmyjy'):
    return "".join((o, vt, s))
```



### 那有没有那种限制只能使用关键字参数的语法

- 就是利用` * `号
- * 号, 表示的是它的左侧

```py
```

## 解包参数

### *args

### **kwargs，关键字参数

- 使用2个星号，对应的是关键字参数
- 将这个字典给解包成关键字参数
- 使用**kwargs，将1,2,3,6 给解包，分别传递到 a,b,c,d 4个形参里去

```py
kwargs = {'a': 1, 'b': 2, 'c': 3, 'd': 6}

def myfunc(a,b,c,d):
    print(a,b,c,d) # 1 2 3 6, 将kwargs 这个字典给解包成关键字参数

myfunc(**kwargs) # 使用的是2个星号

# 使用**kwargs，将1,2,3,6 给解包，分别传递到 a,b,c,d 4个形参里去
```

### 补充说明
- `*args` 只能收集「位置参数」, 无法收集「关键字参数」(关键字参数需用 `**kwargs` 收集, 打包为字典)；
- `*args` 在函数参数列表中, 必须放在「显式位置参数」之后 和 `**kwargs` 之前。


## global语句
```py
x = 280

def myfunc():
    global x
    x = 520
    print(x)

myfunc() # 520

print(x) # 520
```


## 嵌套函数

> 在实际开发中，很有用

### 示例一

```py
def funA():
    x = 520
    def funB():
        x = 880
    print("In funB, x =", x)
    print("In funA, x =", x)

funB() # NameError: name 'funB' is not defined. Did you mean: 'funA'?

def funA():
    x = 520
    def funB():
        x = 880
        print("In funB, x =", x)
    funB()
    print("In funA, x =", x)

funA()
# In funB, x = 880
# In funA, x = 520
```

### 示例二

```py

```



## 闭包
1. 函数内部可以访问外部函数的变量(涉及到一个作用域的问题)
2. 返回的是一个函数
### 核心技巧
1. 利用嵌套函数的外层作用域具有记忆能力这个特性, 让数据保存在外层函数的参数或者变量中
2. 将内层函数作为返回值给返回，这样就可以从外部间接的调用到内层的函数

**这2个点就是闭包的生成原理**



## nonlocal
- nonlocal语句, 如果我们非要在内部函数去修改外部函数的变量
- 了解即可，轻易不要用

```py
def funA():
    x = 520
    def funB():
        nonlocal x # 可理解为，不使用全局变量
        x = 880
        print("In funB, x =", x)
    funB()
    print("In funA, x =", x)

funA()
# In funB, x = 880
# In funA, x = 880
```



## LEGB 规则

> 掌握了LEGB 规则，相当于掌握了：Python 变量的解析机制

- Local
- Enclosed, 是嵌套函数的外层函数作用域
- Global, 全局作用域
- Build-In， 也叫内置作用域

### 优先级，G > B

- 当局部作用域与全局作用域发生冲突的时候, Python会使用局部作用域的变量, 除非你使用`Global`语句, 进行特别的声明
- 然后当函数嵌套发生的时候, 局部作用域又会覆盖外层函数的这个作用域, 除非你使用`nonlocal`语句进行声明

**切记：不要使用内置函数名，作为变量名**

```py
str = '变量名使用了python中的内置函数，引发的问题'

str(520) # TypeError: 'str' object is not callable

# LEGB 法则，G > B， G 就把B 给覆盖了，str 的Build-In， 就被毁了
```

---
## 装饰器—函数

能不能把一个函数作为参数传递给另一个函数呢？作为参数传递给另外一个函数呢?

```py
def myfunc():
    print("正在调用myfunc...")

def report(func):
    print("主人，我要开始调用函数了..")
    func()
    print("主人，我调用完函数啦，快夸夸我^o^")

report(myfunc)
# 主人，我要开始调用函数了..
# 正在调用myfunc...
# 主人，我调用完函数啦，快夸夸我^o^
```

4. 写一个，时间管理大师的函数

> 通过`time `模块的`time()`函数运行时间的一个方式，

```py
import time

def time_master(func):
    print("开始运行程序..")
    start = time.time()
    func()
    stop = time.time() # 计算的是时间戳
    print("结束程序运行..")
    print(f"一共耗费了 {(stop-start): .2f} 秒。")
    
def myfunc():
    time.sleep(2)
    print("Hello Hmyjy.")

# 主动调用time_master 函数
time_master(myfunc)
# 开始运行程序..
# Hello Hmyjy.
# 结束程序运行..
# 一共耗费了  2.00 秒。
```


- 计算耗时思想, 函数执行前,打印时间
- 函数执行后，再次打印时间（不是接口请求的话，可以加延迟2秒后，再执行函数）
- 两者的时间差，就是函数执行所消耗的时间，也就是函数运行的时间。

- 那么我们这个`time_master()`函数
- 那么它最后得到的时间呢



- 但是想要打印函数运行，需要的时间, 都要显示的去调用这个time_master()函数才行
- 这就是装饰器存在的意义
- 更好的方案是在调用myfunc()函数的时候，它能够自觉地去执行time_master()函数
- 到这里，引入了装饰器的概念

> 学会了Python的装饰器，很有用，能做很多事情

- 装饰器有2个特性

1. 将内层函数作为返回值返回
2. 拿函数当参数

2者综合起来，就是装饰器

- `@` + 装饰器的名字，这是一个**语法糖**

```py
import time


def time_master(func):
    def call_fun():
        print("开始运行程序..")
        start = time.time()
        func()
        stop = time.time()  # 计算的是时间戳
        print("结束程序运行..")
        print(f"一共耗费了 {(stop-start): .2f} 秒。")
    return call_fun

@time_master
def myfunc():
    time.sleep(2)
    print("Hello Hmyjy.")

myfunc()
# 开始运行程序..
# Hello Hmyjy.
# 结束程序运行..
# 一共耗费了  2.00 秒。
```


### 如果不用装饰器语法糖，代码则是这样的

```py
import time

def time_master(func):
    def call_fun():
        print("开始运行程序..")
        start = time.time()
        func()
        stop = time.time()  # 计算的是时间戳
        print("结束程序运行..")
        print(f"一共耗费了 {(stop-start): .2f} 秒。")
    return call_fun

def myfunc():
    time.sleep(2)
    print("Hello Hmyjy.")

funA = time_master(myfunc)

# 后面我们调用myfunc的时候我们并不是直接去调用myfunc
# 而是把myfunc这个函数作为一个参数，塞到上面的这个装饰器里面
# 塞到上面的这个装饰器里面, 然后去调用这个装饰器
funA() # 不用装饰器的写法
```

### 聊一聊语法糖

- 我们说的语法糖：是某种特殊的语法。
- 有了装饰器，**程序就有了更好的易用性、简洁性、可读性和便捷性**。
- @ + 装饰器函数名称，就是装饰器的语法糖

#### 其他的语法糖

1. 像`f` 字符串，它就是一个语法糖，它是`format` 的一个语法糖

```py
name = 'Hmyjy'
print(f"我的名字是: {name}")
```


- 装饰器用在哪个函数上面，哪个函数就作为装饰器函数的参数传入
    - 可去对比下之前学的es6 里面的，装饰器
    - 使用装饰器实现缓存功能 等等，看下有哪些示例


- 有了装饰器，我们就可以不用修改原来的代码，进而实现其他的逻辑，很灵活，通用
- 任何需要这个装饰器的函数，都可以在其函数定义的上面引入


### 多个装饰器能否同时用在同一个函数上呢?

```py
def add(func):
    def inner():
        x = func()
        return x + 1
    return inner

def cube(func):
    def inner():
        x = func()
        return x * x * x
    return inner

def square(func):
    def inner():
        x = func()
        return x * x
    return inner

@add
@cube
@square
def test():
    return 2

print(test())

# 这里有3个装饰器，先去调用 @square， 再去调用@cube, 再是：@add
# 这就是同时使用多个装饰器的场景、还有了解了它的执行顺序
```

### 带参数的装饰器

- 如何给装饰器传递参数呢?

> 多加了一层函数嵌套, 也就是 `def logger(msg):`

```py
import time

def logger(msg):
    def time_master(func):
        def call_func():
            start = time.time()
            func()
            stop = time.time()
            print(f"[{msg}]—共耗费了 {(stop-start):.2f}")
        return call_func
    return time_master

# @logger(msg="A")
def funA():
    time.sleep(1)
    print("正在调用funA...")

@logger(msg="B")
def funB():
    time.sleep(1)
    print("正在调用funB...")

funA()
funB()

# funA 上面假设不使用装饰器语法，则这么写

funA = logger(msg='A')(funA) # 调用一次logger函数，然后将msg 参数传进去。

# 正在调用funA...
# [A]—共耗费了 1.00
# 正在调用funB...
# [B]—共耗费了 1.01
```

#### 不使用装饰器语法

```py
import time

def logger(msg):
    def time_master(func):
        def call_func():
            start = time.time()
            func()
            stop = time.time()
            print(f"[{msg}]—共耗费了 {(stop-start):.2f}")
        return call_func
    return time_master

# @logger(msg="A")
def funA():
    time.sleep(1)
    print("正在调用funA...")

test = logger(msg='A')(funA) # 原理就是： 通过这种函数嵌套的方式来执行， 第一次把参数传递进去，第二次调用把这个函数扔进去，最后再执行最内层的函数。
test()

# 正在调用funA...
# [A]—共耗费了 1.00
```


- nonlocal
- 让它可以修改到外层函数作用域的里面的这个变量, 我们就可以实现了一个带记忆功能的一个函数


## 解包参数，一个星号，两个星号

```py
args = (1,2,3,4)
def myfunc(a,b,c,d):
    print(a,b,c,d) 

myfunc(args) # 会报错，缺少参数, TypeError: myfunc() missing 3 required positional arguments: 'b', 'c', and 'd'

myfunc(*args) # 加上*, 这样就不会报错了, 只传递一个参数的时候，这么用，参数前面加一个*
```

- 引入解包参数，但是如果加上星号，那会解包为1,2,3,4 传入
- myfunc(*args) 这样就不会报错了

- 解包参数的原理：就不再是一个元组了， 它被解包成1,2,3,4,

---


## lambda 匿名函数

> lambda 是一个表达式而非语句，它能够出现在Python语法不允许def语句出现的地方，这是它最大的优势

- 设计这个匿名函数的意义，它希望让lambda 去做那些简单的事情，我们就不用花心思去考虑这个函数叫什么
- map函数中，使用lambda, 求出10以内的所有奇数
- 但由于所有的功能代码都局限在一个表达式中去实现，所以，lambda通常也只能实现那些较为简单的需求，然后def语句则负责用于定义功能复杂的函数
- 一行流，仅用一行代码，快速实现功能

> 语法格式

```Text
lambda arg1, arg2, arg3, ... argN : expression

1. lambda 是关键字
2. 冒号左边是传入函数的参数, 冒号右边是表达式
3. 可以理解为一个极致精简之后的函数, 整个表达式就是一个函数的引用
```

- 使用lambda匿名函数, 求出10以内的所有奇数

```py
# 求出10以内的所有奇数
list_A = filter(lambda x : x % 2 == 1, range(10)) # <filter object at 0x000001E0CD90B370>

print(list(list_A)) # [1, 3, 5, 7, 9]

# 求出10以内的所有偶数
list_A = filter(lambda x : x % 2 == 0, range(10)) # <filter object at 0x000001E0CD90B370>

print(list(list_A)) # [0, 2, 4, 6, 8]
```

- lambda匿名函数，具体使用案例

```python
squareY = lambda y: y * y

print(squareY) # <function <lambda> at 0x000002DEE2E7F920>


lambda x, y: x + y

lambda x: x.split("\n")
```

### 🎯 一句话总结

**`lambda x: x.split("\n")` 就像一个「迷你加工机器」, 它的作用是：接收输入文本, 按换行符切割成列表, 然后输出这个列表。**

---

#### 示例一 (最简洁)
```python
(lambda x: x.split("\n"))
```

#### 示例二：定义正式函数
```python
def split_by_newline(x):
    return x.split("\n")

generate_queries = (
    prompt_perspectives 
    | ChatOpenAI(temperature=0) 
    | StrOutputParser() 
    | split_by_newline  # 使用定义好的函数
)
```

#### 示例三：展开写更清晰
```python
# 分步执行, 更容易理解
result1 = prompt_perspectives.invoke(...)
result2 = ChatOpenAI(temperature=0).invoke(result1)
result3 = StrOutputParser().invoke(result2)
final_result = result3.split("\n")  # 这就是lambda做的事情
```

---



#### 实际应用示例

```python
# 假设 LLM 返回的文本是：
llm_output = """什么是机器学习？
机器学习的应用场景有哪些？
深度学习与机器学习有什么区别？"""

# 经过 lambda 处理：
questions = (lambda x: x.split("\n"))(llm_output)
print(questions)
# 输出: ['什么是机器学习？', '机器学习的应用场景有哪些？', '深度学习与机器学习有什么区别？']
```

---

#### ⚡ 进阶技巧

如果想要更严格的处理, 可以这样写：

```python
# 去除空行和空白字符
lambda x: [line.strip() for line in x.split("\n") if line.strip()]

# 或者只取前N个问题
lambda x: x.split("\n")[:3]
```

---


```py
# 输出labels中我们添加了大量的-100特殊标记, 将其过滤掉后再输出。
tokenizer.decode(list(filter(lambda x: x != -100, train_dataset[0]["labels"])))
```

## 递归

1. 递归函数，在调用的时候，不会立刻去返回
2. 而是经过层层调用
3. 直到遇到符合条件的时候，触发返回机制，接着再逐层的返回。

> 使用递归，把复杂任务，给简化成一个个小问题

### 汉诺塔
> 它就是一个典型的不能按照常规套路出牌的游戏

- 必须先想办法，把压在身上的其他圆盘，给挪开
- 如此往复，直到遇到最顶上的一个圆盘，才可以真正地去移动它。

#### 游戏规则
- 规则一: 一次只能移动一枚金片
- 规则二: 小片必须在大片的上面

#### 思路，先用最简单的3片圆盘，来做移动

- 先借助C，把上面最小的A，移动到C
- 再把B，移动到中间的位置
- 再把最小的A，挪到B
- 然后把最大的圆盘挪到C
- 再把最小的圆盘，挪到A
- B挪到C，再把A挪过去(也就是挪到C，C对应的参数为: z)，完成。

![汉诺塔游戏，使用递归思路解决](/assets/images/python/function/hannuota-1.png)

```py
def hannuota(n, x, y, z): 
    if n == 1:  
        print(x, '-->', z)  # 如果只有 1 层，直接将金片从 x 移动到 z  
    else:  
        hannuota(n-1, x, z, y)  # 将 x 上的 n-1 个金片移动到 y  
        print(x, '-->', z)  # 将最底下的金片从 x 移动到 z  
        hannuota(n-1, y, x, z)  # 将 y 上的 n-1 个金片移动到 z

n = int(input('请输入汉语塔的层数：'))
hannuota(n, 'A', 'B', 'C')
```
### 代码解释
1. 分别将ABC传递到x,y,z三个参数中
2. if `n == 1`的话，也就是汉诺塔的层数只有一层的时候
3. 就直接将×上的金片移动到z上面, 也就是从A到C
4. if `n > 1`, 那么就会进入到 递归程序里
5. 先将`n-1`个金片从`x`移动到`y`(也就是把上面的小的，都先挪开，借助一根柱子)
6. 再将`x`上剩下的一个金片移动到`z`
7. 最后将`n-1`个金片从`y`移动到`z`

### 代码里的难点
- 一下子是x, y, z
- 一下子又是x, z, y
- 最后又是y, x, z

#### 需要分清
1. 一定要分清形参和实参
2. 变来变去的其实是实参
3. 也就是刚开始我们传递进去的ABC这三个值，在变来变去
4. ABC 三个值，通过x,y,z来进行一个传递

#### 代码理解

- 假设`n=3`, 那么第一次调用, 就是：hanoi(3,'A','B','C')
- 按照这个思路去捋

### 汉诺塔函数，执行结果示例

- 层数为5层，输出结果展示

![汉诺塔游戏，层数为5层](/assets/images/python/function/hannuota-2.png)

- 按照以上步骤，就能够把A上面的五个圆盘移动到了C上面

## 函数文档、类型注释、内省--函数

### 函数文档

> 函数文档一定是在函数的最顶部的

- 这就是一个标准的函数文档的写法

```py
def exchange(dollar, rate=6.32):
    """
    功能：汇率转换，美元 -> 人民币
    参数：
    - dollar 美元数量
    - rate 汇率，默认值是 6.32（2022-03-08）
    返回值：
    - 人民币的数量
    """
    return dollar * rate

help(exchange)
# exchange(dollar, rate=6.32)
#     功能：汇率转换，美元 -> 人民币
#     参数：
#     - dollar 美元数量
#     - rate 汇率，默认值是 6.32（2022-03-08）
#     返回值：
#     - 人民币的数量
```

### 类型注释

```py
def times(s:str, n:int) -> str:
    return s * n

# 希望调用者传入到s参数中的类型是字符串类型，传递给n的是 int 类型


# 如果我们期待的参数类型是 列表
def times(s:list, n:int) -> list:
    return s * n

print(times([1,2,3], 3)) # [1, 2, 3, 1, 2, 3, 1, 2, 3]

# 如果我们期待的参数类型是 列表, 整数列表
def times(s:list[int], n:int) -> list:
    return s * n

# 如果期待的是字典类型,dict
# 这里面的，[str, int]，约束键的类型要是个字符串，第二个init是它的这个值的类型
def times(s:dict[str, int], n:int = 3) -> dict:
    return list(s.keys()) * n
```

**如果你想让Python真正的做一下检测, 推荐使用第三方模块: Mypy**

### 内省

> 它是指在程序运行的时候能够进行自我检测的一种机制

- Python是通过一些特殊的属性来实现内省的: 
- 内省属性，可以IDE里，输入., 编辑器会自动提示，可以看其他的属性

```py
def times(s:list[int], n:int) -> list:
    return s * n

print(times.__name__)
print(times.__annotations__)
# {'s': list[int], 'n': <class 'int'>, 'return': <class 'list'>}
# 以字典形式，打印出了：我们这个函数里面的三个类型注释
```

## 偏函数，partial

1. 偏函数是指对指定的函数进行二次包装
2. 通常呢是将现有的函数部分参数预先给绑定
3. 从而得到一个新的函数，该函数我们就称之为偏函数。相比原函数, 偏函数具有较少的可变参数, 从而降低了函数调用的难度。
4. 偏函数被调用的时候, 如果提供更多的参数, 它们会被附加到`func函数`的位置参数`args`中;
5. 如果额外的关键字参数, 它们会扩展并重载`func函数`的关键字参数`keywords`.
6. 实现原理大致等价于:

```py
def partial(func, /, *args, **keywords):
    def newfunc(*fargs, **fkeywords):
        newkeywords = {**keywords, **fkeywords}
        return func(*args, *fargs, **newkeywords)
    newfunc.func = func
    newfunc.args = args
    newfunc.keywords = keywords
    return newfunc

# 其实就是闭包，但是使用偏函数更简单了，我们无需关注细节实现，拿来即用
```

> 偏函数的作用就是将一个函数的这个多个参数给拆分, 多次进行传递的样子

```py
import functools


square = functools.partial(pow, exp=2)

print(square(2)) # 4

cube = functools.partial(pow, exp=3)

print(cube(2)) # 8
```

- print(), 在打印时，会把转义字符(eg: \n) 这种转义字符给解析出来，所以打印出来的内容是带格式的。


## 高阶函数

### 特点
1. 函数是可以被当作变量一样传来传去，自由传递
2. 那么当一个函数接收另一个函数，作为参数的时候呢, 这种函数我们就把它称之为**高阶函数**

### 高阶函数有哪些

- map、filter、reduce函数(被收录到`functools` 库里去了)
- min、max、salty也可以算是高阶，因为它们的key 参数，接收的正是一个函数对象

**高阶函数，可以看作是python 编程的灵魂所在, Python专程为此搞了一个模块叫做functools**


## functools 库

> 包含了非常多实用的高阶函数以及装饰器

```py
import functools

# 语法
# functools.reduce(function, iterable[, initializer])

import functools

def add(x, y):
    return x + y

print(functools.reduce(add, [1,2,3,4,5,6])) # 21

# 使用lambda, 省略 add 函数定义
print(functools.reduce(lambda x, y: x+y, [1,2,3,4,5,6]))
```

### 装饰器副作用

#### @wraps 装饰器使用

- `@wraps`, 其实是为了解决麻烦创造出来的新东西

```py
import time

def time_master(func):
    def call_func():
        start = time.time()
        func()
        stop = time.time()
        print(f"—共耗费了 {(stop-start):.2f}")
    return call_func

@time_master
def myfunc():
    time.sleep(2)
    print("Hello Hmyjy.")

myfunc = time_master(myfunc) # 使用同名的变量，对上面的，定义的函数，进行覆盖。

print(myfunc.__name__) # myfunc的名字竟然不叫`myfunc`而叫`call_func`
```

- `@time_master`这个装饰器只是一个语法糖, 其实是在调用call_func()函数
- 所以我们这里使用name 属性进行内省的时候, myfunc._name_, 输出的是：'call_func'
- 这个其实就是装饰器的一个副作用, 因此又发明了这个@wraps装饰器来装饰装饰器

```py
import time
import functools

def time_master(func):
    @functools.wraps(func) # 我们把这个真正的函数给作为参数传给这个wraps，副作用就没了
    def call_func():
        start = time.time()
        func()
        stop = time.time()
        print(f"—共耗费了 {(stop-start):.2f}")
    return call_func

@time_master
def myfunc():
    time.sleep(2)
    print("Hello Hmyjy.")

myfunc = time_master(myfunc)

print(myfunc.__name__) # myfunc, myfunc 的 name，还是 myfunc
```


## 生成器

> 有没有办法让函数在退出之后, 还能保留状态呢？

- 过多的使用全局变量会污染命名空间
- 闭包的定义呢又相对复杂
- 有没有一种既简单又安全的方法呢？

> 生成器，generator，定义一个生成器很简单。
- 就在函数中使用yield表达式来代替

```py
def counter():
    i = 0
    while i <= 5:
        yield i
        i += 1

print(counter()) # <generator object counter at 0x000001F8D8F35B40>
# 输出的类型是生成器对象。

# 方式1：使用 next() 函数逐个获取值（手动控制）
gen = counter()  # 获取生成器对象，此时函数未执行
print(next(gen))  # 0（首次执行，暂停在 yield 处）
print(next(gen))  # 1（从暂停位置继续执行）
print(next(gen))  # 2
print(next(gen))  # 3
print(next(gen))  # 4
print(next(gen))  # 5
# print(next(gen))  # 超出范围，抛出 StopIteration 异常

# 方式2：使用 for 循环遍历（推荐，自动处理 StopIteration 异常）
print("\nfor 循环遍历结果：")
for num in counter():
    print(num, end=" ")  # 输出：0 1 2 3 4 5

# 方式3：转换为列表/元组（一次性获取所有值，本质是遍历生成器）
gen_list = list(counter())
print("\n\n转换为列表：", gen_list)  # 输出：[0, 1, 2, 3, 4, 5]
gen_tuple = tuple(counter())
print("转换为元组：", gen_tuple)  # 输出：(0, 1, 2, 3, 4, 5)
```
### 实现生成器的两种方法

> 生成器表达式: generator expression

- 一个就是将普通函数里面的return 替换成yield表达式, 也就是 def + yield 关键字
- 第二个，就是直接使用这个**生成器表达式**： 圆括号 () 包裹，类似列表推导式

```py
t = (i ** 2 for i in range(10))

print(next(t))
print(next(t))
print(next(t))

# 0
# 1
# 4
```

**这种利用推导的形式，获得生成器的方法，就称之为：生成器表达式**

> 注意：列表有推导式，字典也有推导式，但是元组没有推导式

---

```py
gen_expr_obj = (i for i in range(6))  # range(6) 对应 0-5，圆括号标识生成器表达式


# 3. 带条件判断的生成器表达式（示例：生成 0-10 中的偶数）
even_gen_expr = (x for x in range(11) if x % 2 == 0)
print("\n0-10的偶数序列：", list(even_gen_expr))  # 输出：[0, 2, 4, 6, 8, 10]
```

### 生成器的2个特点
1. 记住当时的状态
2. 第二个是支持`next()`函数


### 生成器函数

> 斐波那契数列: 每一个新的数据，都等于前2个数的和

```py
# 由于我们在函数中没有设置结束条件
# 这样我们就得到了一个永恒的斐波那契数列生成器
def fib():
    back1, back2 = 0, 1
    while True:
        yield back1
        back1, back2 = back2, back1 + back2

f = fib()

print(next(f))
print(next(f))
print(next(f))
print(next(f))
print(next(f))

# 0
# 1
# 1
# 2
# 3

# 只要我们调用next(f), 就可以继续生成一个新的这个斐波那契数
```


## 递归, recursion

> 其实是属于算法的范畴

1. 自己调用自己
2. 设置恰当的结束条件

普通程序员用迭代，天才程序员用递归

- 但注意，递归有性能问题，多层函数依次放入栈里，先执行最低层的函数，依次往上执行
- 每一次调用递归函数，不会立即返回，而是要等到最底层的那个函数返回，然后呢在一层一层地往上走

### 学习了函数递归之后

- 求一个数的阶乘！

一个正整数的阶乘是指，所有小于等于该数的正整数的积，5的阶乘是1*2*3*4*5

- 两个实战题目
1. 求一个数的阶乘！
2. 斐波那契数列
#### 两种写法

1. 一个是迭代的形式实现，迅速返回结果。
2. 一个是，递归的方法实现，返回速度慢，递归会导致效率问题。

```py
def factIter(n):
    result = n
    for i in range(1, n):
        result *= i
    return result

print(factIter(5)) # 120
```

- 这是使用迭代的形式来实现的


#### 递归的实现方式

```py
def factRecur(n):
    if n == 1:
        return 1
    else:
        return n * factRecur(n-1)

print(factRecur(5)) # 120
```

- 使用递归的实现方式，然后**让参数在每次调用的时候都递减一下**，当检测到参数的值为1的时候就停止递归

> 递归函数，使用规律， 数字递减

- eg: 依次缩小数组长度，比如pop 元素减少，等数组长度为1 时，触发结束条件。


## python 官方文档

[python 官方文档](https://peps.python.org/pep-3107/)


### 装饰器之`@override`

```py
@override
async def _run_async_impl(
    self, ctx: InvocationContext
) -> AsyncGenerator[Event, None]:
    """
    """
```
