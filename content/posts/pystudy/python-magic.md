## Python 里的魔法

### 类里面的魔法方法

1. `__init__`
2. `__new__`
3. `__del__`

#### __init__

- 语法

```Text
__init__(self[, ...])
```

- 能够在对象初始化的时候，实现个性化定制
- 它的超能力就是：在类实例化对象的时候，自动进行调用(ps: 我们自己写的，自定义函数，可没有这个功能)

> 其实，从对象创建到销毁，Python都提供了相对应的魔法方法

- 通过对魔法方法进行重写, 我们就可以根据需求，自行修改
- 学会面向对象编程，可以实现很多功能
- 学会魔法方法则是让你站在人生巅峰，因为对象听你的

#### __new__

- `__init__()`虽然说是对象构建的时候调用的方法, 但参与构建对象的还有一个`__new__()`方法
- 它是在__init__()之前被调用的, 事实上对象是由`__new__()`方法来创建的

- 语法, cls 是类
```Text
__new__(cls[, ...])
```

- 所以, 我们看到它的第一个参数是`cls`, **是类，而不是self**
- 所以对象的诞生流程是先调用`__new__()`方法，创建一个类的实例
- 然后将其传递给`__init__()`方法，再进行个性化定制这么一个流程
- 当我们用类，实例化一个对象的时候，事实上这个对象是由`__new__` 方法，创建的

> 那么，是哪一个魔法方法创建了实例对象呢? 或者说，实例化对象中调用的第一个魔法方法是什么?

- 答案必须是: `__new__()` 方法, 因为`__init__()` 方法中的`self` 就是new 返回的，有了`self`才有这个对象
- 才有了这个方法跟对象的绑定
- 但是，需要重写`__new__()` 方法的情况其实极少
- 有2种情况

1. 一种情况是在元类中去定制类
    - 元类, 是一个更高级的概念了, 是Python中最难理解的概念之一, 被称之为魔法方法背后的魔法方法
2. 另一种情况**是在继承不可变数据类型**的时候, 如果我们想做一些改动，就可以通过重写`__new__()`方法进行拦截

```py
class CapStr(str):
    def __new__(cls, string):
        string = string.upper()
        return super().__new__(cls, string)
    
cs = CapStr("Hmyjy")

print(cs) # HMYJY
```

- 无论我们参数中传入的是大写字母还是小写字母，拿到手的都是一个由大写字母组成的字符串对象
- 这里，之所以能够对不可变对象进行修改，是因为我们赶**在实例对象被创建之前就进行了拦截**
- 然后，我们才去调用这个`super().__new__()`去创建真正的实例
- 由于CapStr类是继承自str字符串类的, 所以字符串该有的方法它也一并继承了下来

```py
class CapStr(str):
    def __new__(cls, string):
        string = string.upper()
        return super().__new__(cls, string)
    
cs = CapStr("Hmyjy")

# 比如要把cs 变为小写
print(cs.lower()) # hmyjy

# 再比如把cs 变为首字母大写

print(cs.capitalize()) # Hmyjy
```

#### __del__

- 讲完了对象的构造，那么删除的时候呢
- 当对象即将被销毁的时候, 也会调用一个魔法方法，叫做: `__del__(self)`

- 语法

```Text
__del__(self[, ...])
```

- Python跟大多数面向对象的编程语言一样, 都是引入了垃圾回收机制garbage collection
- 简答来说，就是：当检测到一个对象没有任何引用的时候，才会将它销毁
- 所以我们只要在`del c`之前将c给送出去(也即是，将c 赋值给其他变量)
- 那么`del c`理论上就不会调用到`__del__()`魔法方法了, 因为，此时这个对象还存在引用

```py
class C:
    def __init__(self): 
        print("我来了~") 
    def __del__(self): 
        print("我走了~")
c = C()
d = c # 将c的引用给了d

# 但是这一步，竟然打印了`我走了~`, 可能跟：在交互式环境中，当程序执行完毕后，解释器会清理所有对象
del c # 删除c 的话，不会执行__del__()魔法方法, 因为，此时这个对象还存在引用


# 但是del d, 就会执行__del__()魔法方法了

# del d
```

### Python的引用计数机制

```py
class C:
    def __init__(self): 
        print("我来了~") 
    def __del__(self): 
        print("我走了~")

print("开始执行...")
c = C()      # 输出：我来了~
d = c        # 引用计数=2
print("删除c...")
del c        # 引用计数=1，没有输出！
print("c已删除，但对象还在")
print("删除d...")
del d        # 引用计数=0，输出：我走了~
print("程序结束")
```

#### 正确的理解

```py
c = C()  # 引用计数=1
d = c    # 引用计数=2

del c    # 引用计数=1 → 对象还在，不执行__del__
# 此时可以通过 d 访问对象

del d    # 引用计数=0 → 执行__del__
```

### 烧脑环节，对象的重生

- del方法可以通过创建一个该实例的新引用来推迟其销毁, 这也被称之为对象的重生(引用自官方文档)
- 虽然对象通过del语句删除了，但如果能够在对象被销毁之前，将self给送出去，那么这个对象就算是得以重生了
- 销毁一个对象，是del加上一个对象名
- `del x` 是一个语句，我们没办法执行这个语句的同时，又把它的返回值赋值给另一个变量去存储
- 那么通过返回值把这个self给送出去，这条路就行不通了

> 方法其实也是一个函数, 只是多了一个对象绑定的操作和参数

- 所以可以使用： global语句

```py
class D:  
    def __init__(self, name):  
        self.name = name  
    def __del__(self):  
        global x
        x = self

d = D("寒梦又见远")
# print(d.name)
del d # 就是把这个对象d给删除了

# print(d) # NameError: name 'd' is not defined. Did you mean: 'D'?

# 但是由于我们在__del__()这个魔法方法里面, 创建了一个全局变量x
# 我们可以访问到x
print(x) # <__main__.D object at 0x000001CC6AC170E0>, 它事实上就是这个对象d

# 因为它在销毁的时候把self又给送出来了

print(x.name) # 寒梦又见远
```

#### 还有一种方法

- 非必要，尽量不要使用全局变量，因为**会污染命名空间**
- 另外一种方式实现，我们是不是可以在对象被销毁之前，让它去调用一个函数
- 然后通过参数传递的形式将self给传出去

> 因此，另外一种方法就是通过函数调用的形式, 将这个对象，将这个`self`给保存起来

```py
# 在__init__()方法里，实现
class E:
    def __init__(self, name, func):
        self.name = name
        self.func = func
    def __del__(self):
        self.func(self) # 我们可以通过self.func()去调用这个函数， 同时把这个self通过参数的形式给传递进去
```

- 我们可以通过`self.func()`去调用这个函数
- 同时把这个`self`通过参数的形式给传递进去



#### 回想下闭包

- Python闭包会通过某种方式， 将外层函数的局部变量给保存下来
- 我们这里来定义一个闭包函数

```py
class E:
    def __init__(self, name, func):
        self.name = name
        self.func = func
    def __del__(self):
        self.func(self)

def outter():
    x = 0 # 外部函数的局部变量
    def inner(y=None):
        nonlocal x # 声明要使用外部函数的 x
        if y:
            x = y # 修改外部函数的 x
        else:
            return x
    return inner


f = outter()
e = E("hmyjy", f)

print(e.name)

del e

g = f()
print(g) # <__main__.E object at 0x000001FB82E67230>, 跟删除之前的e 是一样的
# 也就是 e 初始化的name = 'hmyjy' 的对象又重生了
```

- 这里定义为闭包函数的原因，是为了让`self`保存在外部函数的`x`变量中
- 内部函数的作用呢，是用于窃取这个`self`对象
- 在`__del__()`魔法方法中, 调用它的时候是带参数的, 它就把这个参数给存储起来
- 如果在外部调用这个函数, 它不带参数，就像上面示例中的`g = f()`, 它不带参数，那就是使用默认值None
- 那么它就会返回刚刚拿到的`self`对象



### 运算相关的魔法方法大合集

1. Python的除法其实还细分为**真除法**和**地板除**两种
- 真除法，`/`
- 地板除, `//`
2. 还有求余数、幂运算 等

> 重写__add__

```py
class S(str):
    def __add__(self, other):
        return len(self) + len(other) # self 是自己(+左边的对象)， other 是别人(也就是加号右边的对象)

s1 = S("Hm")
s2 = S("yjy.")

print(s1 + s2) # 6

# 这个__add__重写后，是 + 前面这个对象的方法，而不是+后面的
# 根据示例，可看出来
print(s1 + "Python") # 8
print("Python" + s1) # PythonHm
```

- 重写之后，不要拼接的效果了，而是计算2者的长度相加之后的值
- 也就是两个字符串的总字符个数

**魔法方法的作用，就是拦截。**

> 重写__radd__, 它是**反算术运算的**魔法方法

- `__radd__(self, other)`, x+y(由运算符右侧的对象y触发)

```Text
__radd__方法调用前提: 
当两个对象相加的时候, 如果左侧的对象和右侧的对象不同类型, 
并且左侧的对象没有定义__add__()方法, 或者其__add__()返回NotImplemented, 
那么Python就会去右侧的对象中找查找是否有_radd_()方法的定义。

2个条件
1. + 左侧、右侧 是不同对象
2. 且 + 左侧的对象，没有定义__add()__方法 or  __add__()返回NotImplemented
```


```py
class S1(str):
    def __add__(self, other):
        return NotImplemented # 代表是未实现的方法, 明确代表未实现

class S2(str):
    def __radd__(self, other):
        return len(self) + len(other)

s1 = S1("Apple")
s2 = S2("Banana")
print(s1 + s2) # 11

"""
s1 重写了 __add__
s2 重写了 __radd__

1. 还是得到两个字符串的一个总字符个数
2. 这里能够成功地调用到S2的_radd__()方法，首先， 是因为S2实现了_radd__()方法, 其次 S1和S2两个，是基于不同类的对象
3. 且S1里边，必须不能实现__add__() 方法
4. 不然，还是会优先去执行左侧对象的__add__() 方法
5. 这里, 我们的__add__() 方法返回这个 Notlmplemented, 含义: 就是明确表示这个方法未实现
6. 或者，我们S1不写这个__add__() 方法，直接来个pass, 输出的也是两者字符串字符数的长度。
"""
```

- i 开头的，也就是增强赋值运算符, 这个执行的是**运算兼赋值的操作**
- `+=`, 也就是说它会修改对象自身, 重新定一个同名的类就把原来的给覆盖了

```py
class S1(str):
    def __iadd__(self, other):
        return len(self) + len(other)

class S2(str):
    def __radd__(self, other):
        return len(self) + len(other)

s1 = S1("Apple")
s2 = S2("Banana")

# print() 函数只能接收表达式作为参数
# 赋值语句（如 s1 += s2）是一个语句，不是表达式，不能作为函数参数
# print(s1 += s2)

# 方法1：先执行赋值，再打印
s1 += s2 # 相当于: s1 = s1.__iadd__(s2)
print(s1) # 11
print(type(s1)) # <class 'int'>, 变成了一个 int  类型的
```

- 使用**增强赋值运算符**一定要先想清楚，别把自己的对象给搞丢了，也就是类型被改变了
- `+=`的左侧的这个对象没有实现`__iadd__()`方法, 那么Python 就会退而求其次，使用相应的_add_0方法和_radd_0方法来替代
- s2 没有实现add 却有radd 方法

```py
class S2(str):
    def __radd__(self, other):
        return len(self) + len(other)

s2 = S2("Banana")
s2 += s2
print(s2) # 现在s2就变成了两个'Banana'加到一块了是不是
# 再来看下s2的类型，type(s2)
# 但是不是应该计算两者的字符数吗
# 毕竟我们在S2里边它有去定义这个__radd__()
# 它的__radd__(), 就是：len(self) + len(other)
# 因为要成功的调用__radd__()这个方法

"""
它是有条件的，
1. 首先, 两个对象要基于不同的类
2. 这里S2和S2都是相同的类，所以它不会去调用这个__radd__()方法，
3. 而是去它的父类，它的str 这个父类里面去查找_add__（）方法
4. 得到的就是字符串的拼接， 
"""
```

- 魔法方法并不仅仅只能拦截运算符， 它连发生在对象的内置函数， 比如说这个`__int__`函数，
- 通常, 如果我们希望将一个对象转换为整数的形式，那么就会想到使用这个`__int__()`这个内置函数，它事实上也有对应的拦截的魔法方法，我们就可以轻松的去实现一个将中文转换为整数的对象
- 默认的`int()`函数就能够实现，这里我们是对`__int__()`进行了拦截，在它原来的基础上增加了对中文的识别

```py
class ZH_INT:
    def __init__(self, num):
        self.num = num

    def __int__(self):
        try:
            return int(self.num)
        except ValueError:
            zh = {
                "零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9,
                "壹": 1, "贰": 2, "叁": 3, "肆": 4, "伍": 5, "陆": 6, "柒": 7, "捌": 8, "玖": 9
            }
            result = 0

            for each in self.num:
                if each in zh:
                    result += zh[each]
                else:
                    result += int(each)
                print(result) # 1、10、100
                result *= 10
            return result // 10

# n = ZH_INT("520")
# print(int(n)) # 520, 默认的int函数就能实现

n1 = ZH_INT("壹零零")
print(int(n1)) # 100
n2 = ZH_INT("五贰零")
print(int(n2)) # 520

"""
代码解析
1. 如果读取到的是一个包含中文数字的这个字符串，就可以通过字典映射的方式，将中文数字转化为整数，
2. 函数体中使用异常捕获的技巧，如果传递的是包含中文数字的字符串，那么内置的int()函数是解决不了的，它就会抛出一个 ValueError 的异常，
3. 如果读取到的是一个包含中文数字的这个字符串，就会去执行except里边的内容
"""
```

### 运算符魔法方法

```py
class S1(str):
    def __add__(self, other):
        return len(self) + len(other) # 重写__add__方法，不要拼接的效果了，要两者的字符的字符数长度

class S2(str):
    pass
    # def __radd__(self, other):
    #     return len(self) + len(other)

s1 = S1("Apple")
s2 = S2("Banana")
print(s1 + s2) # 11, s1+s2其实就相当于s1.__add__(s2)
print("Hmyjy" + s2)
```


- `"Hmyjy" + s2`，输出的依旧是拼接的效果: `HmyjyBanana`
```py
class S2(str):
    def __add__(self, other):
        return len(self) + len(other)

s2 = S2("Banana")
print("Hmyjy" + s2) # HmyjyBanana, 因为 s2 没有去➕别人， + 别人，才是计算长度
```

### 属性访问相关的魔法方法

> 通过点号(.)我们不仅可以访问一个已有的属性, 还可以创建一个未曾有过的属性

- hasattr, 对象里是否有某个属性
- getattr, 获取对象里的某个属性的值
- setattr, 用于设置对象中指定属性的值
- delattr, 删除对象里的某个属性

```py
class C:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
        
c = C("hm", 18)

print(hasattr(c, "name"))

# print(getattr(c, "name")) # hm

# 如果我们想要去获取一个私有变量的值，需要知道name mangling(名字改编术)的一个规则
# 也就是：下横线加上类名再加上变量的名字

# print(c._C__age) # 18
print(getattr(c, "_C__age")) # 18

setattr(c, "_C__age", 20)
print(getattr(c, "_C__age")) # 20

delattr(c, "_C__age")

print(hasattr(c, "_C__age")) # False
```

#### 属性访问相关的魔法方法拦截

- 然后呢我们就`return super().__getattribute__()`
- 那么这个`__getattribute__()`这个魔法方法是干嘛的呢?
- 它是只有在用户**试图去获取一个不存在的属性**的时候, 才会被触发的魔法方法


```py
class C:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def __getattribute__(self, attrname):
        print("拿来吧你~")
        return super().__getattribute__(attrname)

    def __getattr__(self, attrname):
        if attrname == "Hmyjy":
            print("I love Hmyjy.")
        else:
            raise AttributeError(attrname)


c = C("hm", 18)
# getattr(c, "name")

# getattr(c, "_C__age")

# getattr(c, "age") # AttributeError: 'C' object has no attribute 'age'

getattr(c, "Hmyjy")
# 拿来吧你~
# I love Hmyjy.

# c.x # AttributeError: x, 属性不存在的异常
# 如果我们去访问一个不存在的属性，那么这个_getattribute_()的这个魔法方法会被先响应，输出：拿来吧你~
# 然后才会给到这个__getattr__()的魔法方法
```

- 赋值属性对应的是 setattr()魔法方法

```py
class D:
    def __setattr__(self, name, value):
        self.name = value

d = D()
d.name = "寒梦"
```

- 这段代码存在**无限递归错误**：
- 当执行`d.name = "寒梦"`时，会触发`__setattr__`方法；而方法内的`self.name = value`又会再次调用`__setattr__`，形成循环调用，最终导致`RecursionError`(死循环)。
- 执行`d.name = "寒梦"`， 就等价于`self.name = name`

#### 修正后写法：
若要正确设置属性，可通过`super()`调用父类的`__setattr__`方法：
```python
class D:
    def __setattr__(self, name, value):
        super().__setattr__(name, value)  # 调用父类方法避免递归
```

#### 或者使用`__dict__`属性

```python
class D:
    def __setattr__(self, name, value):
        self.__dict__[name] = value
```

1. **`self.__dict__`的用法**：
   `__dict__`是类实例的属性字典，直接操作它可以避免触发`__setattr__`的递归调用（解决了上一版代码的无限递归问题）。

2. **使用效果**：
   当执行`d = D(); d.name = "寒梦"`时，会通过`self.__dict__["name"] = "寒梦"`将属性存入实例的属性字典中，不会产生递归错误。

3. 避免了递归错误

- 另外，我们还是需要利用这个字典来实现属性的删除操作

```py
class D:
    def __setattr__(self, name, value):
        self.__dict__[name] = value

    def __delattr__(self, name):
        del self.__dict__[name]


d = D()
d.name = "寒梦"

print(d.__dict__) # {'name': '寒梦'}

del d.name

print(hasattr(d, "name")) # False

print(d.__dict__) # 变成了空字典: {}
```

### 二进制

- 在计算机的世界里，只有 0 和 1
- 二进制的，进位逻辑： `逢2进1`, 补0

```py
# 想要表示2，就需要去进位 1 + 1 = 10
3 -->> 11

4 -->> 100

5 -->> 101

6 -->> 111

8 -->> 1000
```

- 按位与: `&`、按位或` | `、按位非: `~`



### 当对象被索引的时候, Python究竟会怎么做?

1. python会去调用一个，`__getitem__(self, index)`的魔法方法
2. 这个魔法方法，它既能响应单个下标的索引操作，又能支持代表范围的切片索引方式

```py
# 如果说我们传入的是切片的操作
# 它打印的是一个叫做slice()的一个函数

class C:
    def __getitem__(self, index):
        print(index)


c = C()
# c[2]
# print(c[2:8]) # slice(2, 8, None)

# 这个slice()其实是一个BIF函数
# 切片操作就相当于是它(slice)的一个语法糖
# 我们来验证下，slice()这个函数

s = "I love Hmyjy"
print(s[2:6])  # 输出：'love'
print(s[slice(2, 6)])  # 输出：'love'
print(s[7:])  # 输出：'Hmyjy'
print(s[slice(7, None)])  # 输出：'Hmyjy'
print(s[:4])  # 输出：'I lo'
print(s[slice(None, None, 4)])  # 输出：'Ivm'
```

- 索引、切片、迭代协议

```py
class D:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value


d = D([1, 2, 3, 4, 5])
# print(d[1]) # 2

# 我们尝试对d[1] 进行修改

d[1] = 1
print(d[1]) # 1
```

- `__getitem__`, 不仅仅拦截了索引或切片的操作
```py
d[2:4] = [2, 3]

print(d[:]) # [1, 1, 2, 3, 5]
```

- 与"获取"相关的操作也会被拦截
- eg: for 循环中，每一次循环，Python都要从可选代对象中拿点东西出来
- 这样的操作其实也会触发`__getitem__()`的魔法方法

```py
class D:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index] * 2

    def __setitem__(self, index, value):
        self.data[index] = value


d = D([1, 2, 3, 4, 5])

for e in d:
    print(e, end=' ')

# 给的是1, 2, 3, 4, 5，打印的是2 4 6 8 10 
# 说明有触发：__getitem__()魔法方法
```

- 说明，这个for语句事实上，会去访问这个`__getitem__()`这个魔法方法

### 针对可迭代对象的魔法方法

- `__iter__(self)`
- `__next__(self)`

> 它们对应的BIF函数就是`iter()`函数和`next()`函数

1. 如果一个对象定义了`__iter__()`魔法方法, 那么它就是一个**可迭代对象**
2. 如果一个可迭代对象定义了`__next__()`魔法方法, 那么它就是一个迭代器
3. 列表就是一个可迭代对象，而不是一个迭代器，因为它没有`__next__()`魔法方法

```py
x = [1,1,2,3,5]
dir(x)

next(x) # 会报错: TypeError: 'list' object is not an iterator, 这个列表不是一个迭代器

# 但是，可迭代对象是定义了__iter__()魔法方法的, 只要调用这个方法，就会得到一个相应的迭代器对象

# 例如：我们使用for 语句
# 必然是先将对象传入内置函数iter()中， 并由此拿到一个相应的迭代器
# 因为只有拿到这个迭代器，才能拥有所需的__next__()魔法方法
```

- 我们使用for 语句
1. 必然是先将对象传入内置函数iter()中， 并由此拿到一个相应的迭代器
2. 因为只有拿到这个迭代器，才能拥有所需的`__next__()`魔法方法
3. 然后第二步就是利用`__next__()`魔法方法, 进行真正的迭代操作

#### 模拟一下这个for循环语句的执行流程

1. 我们先调用`iter(x)`, 去获取到这个x列表的一个迭代器对象
2. 然后写一个`while`循环，然后利用`try`
3. 当这个迭代器去到尽头的时候它就会抛出一个`Stoplteration`的异常

```py
x = [1,1,2,3,5]

# 临时变量，用_, 不知道起什么名字，
_ = iter(x)
while True:
    try:
        i = _.__next__()
    except StopIteration:
        break # 迭代器走到尽头，使用break 跳出循环体
    print(i, end=' ') # 1 1 2 3 5
```

#### 代码功能解析
这是Python中**手动迭代可迭代对象**的实现逻辑：
1. **`iter(x)`**：将可迭代对象`x`转换为迭代器（返回`__iter__`方法的结果）。
2. **`next(it)`**：调用迭代器的`__next__`方法，获取下一个元素；当迭代完成时，会抛出`StopIteration`异常。
3. **异常处理**：捕获`StopIteration`后终止循环，实现对可迭代对象的完整遍历。


这种方式等价于`for i in x: print(i, end=' ')`，是`for`循环的底层执行逻辑（`for`会自动处理迭代器的创建与`StopIteration`捕获）。


### 自己来创造一个迭代器对象

- 我们希望`Double`这个类，是一个迭代器，就得实现一个`__iter__()`方法
- 拥有了`__iter__()`方法，它就是一个可选代对象了
- 这个`__iter__()`方法是返回一个迭代器
- 迭代器呢除了拥有`__iter__()`魔法方法，它还必须去定义一个叫做next()的一个魔法方法


```py
class Double:
    def __init__(self, start, stop):
        self.value = start - 1
        self.stop = stop

    def __iter__(self):
        return self

    def __next__(self):
        if self.value == self.stop:
            raise StopIteration
        self.value += 1
        return self.value * 2


d = Double(1, 5)
for i in d:
    print(i, end=' ') # 2 4 6 8 10
```

#### 代码解析与执行结果
这是一个自定义迭代器类，功能是生成`start`到`stop`范围内整数的2倍值：
1. **`__init__`方法**：初始化起始值（`self.value = start - 1`）和终止值（`self.stop`）。
2. **`__iter__`方法**：返回自身作为迭代器（满足迭代器协议）。
3. **`__next__`方法**：
   - 当`self.value`等于`self.stop`时，抛出`StopIteration`终止迭代；
   - 否则将`self.value`加1，返回其2倍值。


**执行结果**：
创建`Double(1, 5)`后，`for`循环会依次输出`2 4 6 8 10`（对应1到5的2倍值）。


#### 上述内容总结

1. 当对象被索引（单下标索引或切片索引），或执行获取相关的操作（如for循环迭代访问）时，
2. Python会自动调用`__getitem__()`方法；
3. 当为索引或切片赋值时，Python会自动调用`__setitem__()`方法。
4. 根据Python的迭代协议，`iter()`函数对应魔法方法`__iter__()`，定义了该方法的对象就是可迭代对象；
5. `next()`函数对应魔法方法`__next__()`，定义了该方法的可迭代对象就是迭代器。
6. 知晓原理后，我们就可以用while循环来手动模拟for循环，**还可以对这两个魔法方法进行重写，实现自己的迭代器！**
7. 除此之外，我们还知道了**切片操作**其实是**BIF函数slice()的一个语法糖**，写起来更加简便，也更易读！

## 代偿 --- 类与对象
### `__contains__(self, item)` 魔法方法

- 这个魔法方法主要是用于实现成员关系的检测
- 它对应的运算符是 `in` 和 `not in`

```py
class C:
    def __init__(self, data):
        self.data = data

    def __contains__(self, item):
        print("嗨~")
        return item in self.data


c = C([1, 2, 3, 4, 5])
# 执行结果
3 in c  # 输出“嗨~”，返回True
6 in c  # 输出“嗨~”，返回False
```

> python 里的魔法方法呢，其实也有很多类似的代偿的实现

1. 迭代，假如你没有定义`__iter__()`和`__next__()`魔法方法
2. 那么当你把对象放到迭代工具中, 比如说放到for循环语句中的时候
3. Python在找不到`__iter__()`和`__next__()`魔法方法的情况下, 就会尝试去查找这个`_getitem_()`的魔法方法


- `__contains__()` 这个魔法方法，也是有代偿的

1. 如果说我们没有实现这个`__contains__()` 这个魔法方法, 
2. 但是，又使用了 `in` 和 `not in`进行成员关系判断
3. 那么Python就会尝试去查找`__iter__()`和`__next__()`魔法方法
4. 如果`__iter__()`和`__next__()`魔法方法的情况下, 还会尝试去查找这个`_getitem_()`的魔法方法

```py
class C:
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        print("Iter", end=' -> ')
        self.i = 0
        return self

    def __next__(self):
        print("Next", end=' -> ')
        if self.i == len(self.data): # 如果索引等于数组长度了，说明到末尾了(就表示到末尾了)
            raise StopIteration
        item = self.data[self.i]
        self.i += 1
        return item

# 执行示例1:
c = C([1,2,3,4,5])

3 in c # Iter -> Next -> Next -> Next ->

6 in c # Iter -> Next -> Next -> Next -> Next -> Next -> Next ->

# 直到这个迭代器抛出Stoplteration, 还是没有找到，那就返回False, 这是非常智能的一个操作
```

- 如果`__iter__()`和`__next__()` **这2个魔法方法也没有实现**，还会尝试去查找 `__getitem__()` 这个魔法方法

```py
class C:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        print("getItem", end=' -> ')
        return self.data[index]

# 执行示例1:
c = C([1,2,3,4,5])

# 把所有元素都去找了一遍
print(3 in c) # getItem -> getItem -> getItem -> True

# 把所有元素都去找了一遍，没有找到，就返回False
print(6 in c) # getItem -> getItem -> getItem -> getItem -> getItem -> getItem -> False
```

#### 代码功能解析
这是一个自定义迭代器类，通过`__iter__`和`__next__`实现迭代逻辑：
1. **`__init__`方法**：接收一个序列（如列表）并存储到`self.data`。
2. **`__iter__`方法**：
   - 迭代开始时被调用，打印“Iter”；
   - 初始化索引`self.i = 0`，返回自身作为迭代器。
3. **`__next__`方法**：
   - 每次迭代时被调用，打印“Next”；
   - 当索引`self.i`等于`self.data`长度时，抛出`StopIteration`终止迭代；
   - 否则获取当前索引对应的元素，索引自增后返回该元素。


#### 执行示例（以`c = C([1,2,3])`为例）：
执行`for x in c: print(x)`时，输出流程为：
`Iter -> Next -> 1Next -> 2Next -> 3Next ->`


- 如果连`__iter__()`和`__next__()`魔法方法都没有, 那么Python还会尝试再找找有没有`__getitem__()`的魔法方法的实现


```py
class C:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        print("Getitem", end=' -> ')
        return self.data[index]


c = C([1, 2, 3, 4, 5])
3 in c # Getitem -> Getitem -> Getitem ->

6 in c # Getitem -> Getitem -> Getitem -> Getitem -> Getitem -> Getitem -> Getitem -> Getitem -> Getitem -> 
```

### 布尔测试

> `__bool__()` 这个魔法方法，用于定义实例被转换为布尔值时的行为。当调用bool(实例)、或在布尔判断（如if 实例:）中使用实例时，会自动调用该方法。

1. 会首先去寻找这个叫做`__bool__()`的魔法方法
2. 如果没有定义`__bool__()`这个魔法方法
3. 那么Python就会去找找是否存在`__len__()`这个魔法方法的定义

```py
class D:
    def __bool__(self):
        print('Bool')
        return True

d = D()
print(bool(d))
# Bool
# True


# 没有定义 __bool__() 的场景，但定义了：__len__()
"""
1. 那么这个魔法方法返回的值是非零, 就是True, 这是__bool__()魔法方法的一个代偿的实现
"""
class D:
    def __init__(self, data):
        self.data = data

    def __len__(self):
        print("Len")
        return len(self.data) # 非0， 就给True


d = D("FishC")
print(bool(d))
# Len
# True

# 如果给一个空字符串，那长度就是0, 返回的就是 False
d1 = D("")
print(bool(d1))
# Len
# False
```

### 跟比较运算相关的魔法方法

1. <, >
2. 等于号(==)以及不等于号(!=)
3. 这些运算符触发的魔法方法

```py
<   __lt__(self, other)
<=  __le__(self, other)
>   __gt__(self, other)
>=  __ge__(self, other)
==  __eq__(self, other) # eq 就是指等于号
!=  __ne__(self, other)
```


#### 使用场景

1. eg: 字符串的比较问题

- 期望它比较的是长度，而不是比较每个字符的这个编码值的大小

```py
class S(str):
    def __lt__(self, other):
        return len(self) < len(other)
    
    def __gt__(self, other):
        return len(self) > len(other)
    
    def __eq__(self, other):
        return len(self) == len(other)


s1 = S("FishC")
s2 = S("fishc")
print(s1 < s2) # False
print(s1 > s2) # False
print(s1 == s2) # True，因为我们重新定义比较的魔法方法，比较的是长度
# 跟这个字符编码，就没有关系了

# 注意！！！
# s1 != s2, 这里返回的, 也是True
print(s1 != s2) # True, 因为没有定义 != 对应的魔法方法，还是走其父类的 != 比较，比较的是编码值

# 同理， <= & >= 的比较，也是一样的道理，没有重写对应的魔法方法，就是走默认的
```

- 修改代码，将置为None, 再进行测试

```py
class S(str):
    def __lt__(self, other):
        return len(self) < len(other)
    
    def __gt__(self, other):
        return len(self) > len(other)
    
    def __eq__(self, other):
        return len(self) == len(other)

    __le__ = None # <=
    __ge__ = None # >=
    __ne__ = None # !=

s1 = S("FishC")
s2 = S("fishc")

# 注意！！！
# 直接抛出了这个TypeError 这个异常
print(s1 <= s2) # TypeError: 'NoneType' object is not callable
print(s1 >= s2)
print(s1 != s2)
```

- 再回到，`__contains__()` 这个魔法方法，

1. 如果我们没有去定义这个`__contains__()`魔法方法, 
2. 那么Python就会尝试去查找`__iter__()`和`__next__()`这2个魔法方法进行代偿
3. 但是，如果我们将`__contains__` 置为 None

> 这种时候，就会报错了，报错：TypeError 异常

1. 因为，我们明确把这个`__contains__()` 这个魔法方法赋值为None
2. 就明确表示说，我们不希望关系判断这种事情出现

```py
class C:
    def __init__(self, data):
        self.data = data

    def __iter__(self):
        print("Iter", end=' -> ')
        self.i = 0
        return self

    def __next__(self):
        print("Next", end=' -> ')
        if self.i == len(self.data): # 如果索引等于数组长度了，说明到末尾了(就表示到末尾了)
            raise StopIteration
        item = self.data[self.i]
        self.i += 1
        return item
    
    __contains__ = None

# 执行示例1:
c = C([1,2,3,4,5])

print(3 in c) # TypeError: 'C' object is not a container
```


### 对象调用相关的魔法方法

#### 前置知识

1. 在对象中，既可以有属性，也可以有方法
2. python 可以像调用函数一样，去调用一个对象, 前提就是：需要这个对象的类去定义一个叫做`__call__()`的魔法方法


- `__call__(self[, agrs...])`
- `__call__`是Python类的特殊方法，定义后可让类的**实例像函数一样被调用**。

```python
class C:
    def __call__(self, *args, **kwargs):
        # 方法逻辑
        print('对象调用，执行了~~~')
        return None

c = C()

# 将一个对象，像一个函数似的，去调用
print(c()) # 对象调用，执行了~~~
```


#### 核心作用
当实例对象被以“函数调用”的形式执行（如`obj()`、`obj(参数1, 参数2)`）时，会自动触发`__call__`方法，并将传入的参数传递给该方法。

```python
class Calculator:
    def __call__(self, a, b):
        return a + b

calc = Calculator()
result = calc(3, 5)  # 等价于调用calc.__call__(3,5)
print(result)  # 输出8
```


- `__call__()` 该方法常用于实现“可调用对象”，让实例具备函数的行为，常见于装饰器、状态保持型函数等场景。

1. 在对象中既可以有属性，也可以有方法

```py
# 示例1：无参数的__call__
class C:
    def __call__(self):
        print("喵~")

c = C()
c()  # 调用实例，输出“喵~”


# 示例2：支持任意参数的__call__
class C:
    def __call__(self, *args, **kwargs):
        print(f"位置参数 -> {args}\n关键字参数 -> {kwargs}")

c = C()
c(1, 2, 3, x = 250, y = 520)
# 输出：
# 位置参数 -> (1, 2, 3)
# 关键字参数 -> {'x': 250, 'y': 520}
```

---

```py
class Power:
    def __init__(self, exp):
        self.exp = exp  # 存储幂次（如平方的2、立方的3）

    def __call__(self, base):
        return base ** self.exp  # 计算base的self.exp次幂


# 实例化平方对象（幂次为2）
square = Power(2)
print(square(2))  # 2² = 4
print(square(5))  # 5² = 25

# 实例化立方对象（幂次为3）
cube = Power(3)
print(cube(2))   # 2³ = 8
print(cube(5))   # 5³ = 125
```

#### 代码功能解析
这是`__call__`方法的典型应用——**创建带状态的可调用对象**：
1. **`__init__`方法**：初始化时接收“幂次（`exp`）”并存储，作为对象的“状态”。
2. **`__call__`方法**：调用实例时接收“底数（`base`）”，结合已存储的幂次，计算并返回`base ** self.exp`的结果。

#### `__str__`, `__repr__` 和 `eval()`

- `__str__(self)` 和 `__repr__(self)`， 必须是返回字符串的类型

- 参数去引号的结果是裸的FishC，没有引号了，将没有引号的字符串传入`eval()`函数，就会报错

```py
str(123)          # 输出: '123'
repr(123)         # 输出: '123'
str("FishC")      # 输出: 'FishC'
repr("FishC")     # 输出: '"FishC"'
eval("1 + 2")     # 输出: 3

# 将没有引号的字符串传入`eval()`函数，就会报错
eval(str("FishC")) # NameError: name 'FishC' is not defined
```


---


#### 代码示例1（定义`__repr__`）
```python
class C:
    def __repr__(self):
        return "I love FishC"

c = C()
repr(c)  # 输出: 'I love FishC'
str(c)   # 输出: 'I love FishC'（未定义__str__时，str会调用__repr__）
```


#### 代码示例2（定义`__str__`）
```python
class C:
    def __str__(self):
        return "I love FishC"

c = C()
str(c)   # 输出: 'I love FishC'
repr(c)  # 输出: '<__main__.C object at 0x000001D56BCE0790>'（未定义__repr__时，用默认格式）
```


#### 核心逻辑说明
Python中`__str__`与`__repr__`的关系：
1. **`__repr__`**：定义对象的“开发者友好表示”，`repr()`函数会调用它；若未定义`__str__`，`str()`也会调用`__repr__`。
2. **`__str__`**：定义对象的“用户友好表示”，`str()`函数会调用它；若未定义`__repr__`，`repr()`会使用默认的对象标识格式（包含类名与内存地址）。


这两个方法的作用是让对象的字符串表示更符合实际需求，提升调试与展示的可读性。

---


#### 代码示例1（仅定义`__str__`）
```python
class C:
    def __str__(self):
        return "I love FishC"

c = C()
str(c)    # 输出: 'I love FishC'
repr(c)   # 输出: '<__main__.C object at 0x000001D56BCE0790>'（默认格式）

# 列表遍历打印
cs = [C(), C(), C()]
for each in cs:
    print(each)  # 每次打印调用__str__，输出3次"I love FishC"

# 打印列表本身
print(cs)  # 列表元素的展示调用repr()，输出默认对象标识
```


#### 代码示例2（仅定义`__repr__`）
```python
class C:
    def __repr__(self):
        return "I love FishC"

# 列表遍历打印
cs = [C(), C(), C()]
for each in cs:
    print(each)  # 未定义__str__，print调用__repr__，输出3次"I love FishC"

# 打印列表本身
print(cs)  # 列表元素展示调用repr()，输出["I love FishC", "I love FishC", "I love FishC"]
```


#### 核心规则总结
- **`print(对象)`**：优先调用`__str__`；若未定义，则调用`__repr__`。
- **`print(容器对象)`**：容器内元素的展示优先调用`__repr__`（无论是否定义`__str__`）。

这一设计的目的是：`__str__`面向用户展示友好信息，`__repr__`面向开发者提供准确的对象标识（容器打印时需明确元素类型）。


---

- 如果`print(c)`的话，打印的是`data = 250`
- 如果说，直接去访问这个对象的话，那么它得到的是C(250)
- 那我们还可以对它进行一个加法运算



- 同时实现`__str__`, `__repr__`, `__add__` 这3个魔法方法。

```python
class C:
    def __init__(self, data):
        self.data = data  # 初始化存储数据

    def __str__(self):
        return f"data = {self.data}"  # 用户友好的字符串表示
    
    def __repr__(self):
        return f"C({self.data})"  # 开发者友好的对象标识表示

    def __add__(self, other):
        self.data += other  # 定义"+"运算：将other的值加到self.data

# 执行示例
c = C(250)
print(c)   # 调用__str__，输出: data = 250
repr(c)    # 调用__repr__，输出: C(250)
```

- `data = 250` 和 `C(250)`, 两种截然不同的显示形式

#### 方法功能说明
1. **`__str__`与`__repr__`**：
   - `__str__`用于`print()`等场景，返回易读的用户信息；
   - `__repr__`用于`repr()`或容器展示，返回可明确对象类型与参数的标识（通常可直接用于重建对象）。

2. **`__add__`**：
   定义了类实例与其他对象的“+”运算逻辑（此处是将`other`的值累加到`self.data`），让实例支持类似`c + 10`的操作。


- 该类通过特殊方法**实现了自定义的字符串表示与运算逻辑**，让实例的使用更符合Python的内置对象习惯。


### property()--类和对象

- property()函数, 虽然我们习惯叫它“函数”，但其实跟`int()`、`str()`、`float()`函数一样，是一个"Built-in Class"。

```py
class property(fget=None, fset=None, fdel=None, doc=None)
```

1. 首先，`property()`函数用于返回一个property属性对象
2. 返回的这个属性对象的作用, 见代码

```py
class C:
    def __init__(self):
        self._x = 250

    def getx(self):
        return self._x

    def setx(self, value):
        self._x = value

    def delx(self):
        del self._x
    """
    1. 将getx, setx, delx 这三个函数，作为参数传递给这个property()函数
    2. 并且拿到它的返回值，给到x 里面去
    """
    # 现在这个x 就全权代理了这个`_x`
    x = property(getx, setx, delx)


c = C()
# 我们通过对这个x的访问和修改，都会影响到这个`_x`的值
c.x  # 输出: 250

c.x = 520 # 将c.x 设置为:520, 

# 可以发现，_x 已经变成了 520
print(c.__dict__) # {'_x': 520}
```

- 当你进行修改或读取属性时，property会自动检测并在自己参数中自动调用相关操作对应的函数
- `property() `语法糖，主要是将类中的方法伪装成属性进行使用


- 我通过`__getattr__()`、`__setattr__()` 还有`__delattr__()`这三个魔法方法，也可以实现相同的效果

- 使用`__setattr__()`修改某个值， 会陷入递归调用，可以甩锅，让它的父类`super()`函数去解决


使用这个`property()`函数第一个优点就是，简化类似遮遮掩掩的操作

我们这个`property()`函数的前三个参数，它其实都是函数来的，就我们是传入一个函数作为它的参数是吧

装饰器的实现原理，就是通过传入函数参数来实现的

这也是 `property()`函数最经典的应用了

如果我们将 `property()`函数，作为装饰器来使用，会让创建只读属性的工作变得极为简单，



直接我们把这个内置函数作为装饰器来使用

将这个 `property()`函数作为装饰器来使用，会让创建只读属性的工作变得极为简单，也就是说这个e.x它应该是只读的




- 视频最开始代码

```py
class C:
    def __init__(self):
        self._x = 250

    def getx(self):
        return self._x

    def setx(self, value):
        self._x = value

    def delx(self):
        del self._x

    x = property(getx, setx, delx)


c = C()
c.x  # 输出250
c.x = 520
c.__dict__  # 输出{'_x': 520}
del c.x
c.__dict__  # 输出{}
```

#### 代码功能解析
这是通过`property`函数实现**可读、可写、可删除属性**的示例：
`property(getx, setx, delx)`的三个参数分别对应：
1. **`getx`**：属性读取时调用的方法，返回`self._x`；
2. **`setx`**：属性赋值时调用的方法，修改`self._x`；
3. **`delx`**：属性删除时调用的方法，删除`self._x`。


#### 执行逻辑
- 访问`c.x`时，触发`getx()`，返回250；
- 赋值`c.x = 520`时，触发`setx(520)`，`self._x`被更新为520；
- 删除`del c.x`时，触发`delx()`，`self._x`被移除。


- 这种方式实现了属性的完整操作控制，是Python中封装属性的经典写法之一。
- @property
- 使用`__getattr__`、`__setattr__`、`__delattr__` 这3个魔法方法，写法有点麻烦

```py
class D:
    def __init__(self):
        self.x = 250

    def __getattr__(self, name):
        if name == 'x':
            return self._x
        else:
            super().__getattr__(name)

    def __setattr__(self, name, value):
        if name == 'x':
            super().__setattr__('_x', value)
        else:
            super().__setattr__(name, value)

    def __delattr__(self, name):
        if name == 'x':
            super().__delattr__('_x')
        else:
            super().__delattr__(name)


d = D()
d.x
d.x = 520
d.__dict__  # 输出: {'_x': 520}
del d.x
d.__dict__  # 输出: {}
```

### @property 装饰器

- 让创建只读属性的工作变得极为简单

```py
class E:
    def __init__(self):
        self._x = 250

    @property
    def x(self):
        return self._x

e = E()
e.x

# 等价写法

class E:
    def __init__(self):
        self._x = 250
    def x(self):
        return self._x
    x = property(x)

e = E()
e.x
```

---

### 类方法和静态方法

1. 类方法，类里边定义的函数都被称之为方法，**通常定义在类里边的方法，类自己是没有办法直接去调用它的**，需要通过实例化对象来操作才可以
2. 是因为方法需要对象来绑定，顾名思义就是专门用于绑定类的方法，我们可以使用`@classmethod`这个装饰器来实现的

1. `@classmethod`
2. `@staticmethod`


#### 类方法

> 顾名思义就是**专门用于绑定类**的方法， 我们可以使用`@classmethod`这个装饰器来实现

```py
class C:
    def funA(self):
        print (self)

    @classmethod 
    def funB(cls):
        print(cls)
"""
这里不管是 self 参数还是 cls 参数，都是一种约定俗成的叫法, 
是可以使用其他参数名进行代替的，但尽量按约定俗成的来
"""

c = C()
print(c.funA()) # <__main__.C object at 0x0000019CCBE07230>
print(c.funB()) # <class '__main__.C'>
```

> 类方法的特点：就是绑定的是类，而非实例对象

1. 通过创建一个列表来维护**一个类对应的所有对象**
2. 如果在对象中去创建一个跟**类属性**同名的**实例属性**，这里由于`get_count()`是类方法，所以就算不小心**实例属性**覆盖了**类属性**， 也不会影响到**类属性**。


```py
# 需要程序能够统计一下这个对象的数量
class C:
    count = 0
    def __init__(self):
        C.count += 1
    
    @classmethod
    def get_count(cls):
        print(f"该类一共实例化了 {C.count} 个对象。")

# 通过创建一个列表来维护一个类对应的所有对象[c1, c2, c3]
c1 = C()
c2 = C()
c3 = C()

print(c3.get_count()) # 该类一共实例化了 3 个对象。

c1.count = 9 # 给实例对象，增加与类属性，同名的count 属性

print(c3.get_count()) # 该类一共实例化了 3 个对象。

"""
1. 如果，我们给实例对象，增加同名的 count 属性，并不会影响到类属性
2. 如果我们调用`c3.get_count()`，还是3个实例对象
3. 也就是说，实例对象的count属性，不会影响类方法
4. 这里我们也可以直接使用类名来访问类属性：C.count
print(C.count) # 3
"""
```

1. 如果在对象中，去创建一个跟类属性同名的实例属性，那么实例属性就会覆盖类属性
2. 但是由于 `get_count()`是类方法，所以就算不小心实例属性覆盖了类属性，它得到的还是三个实例对象


```py
c1.count = 9 # 给实例对象，增加与类属性，同名的count 属性

print(c1.count) # 9
# 但是我们调用get_count() 这个类方法，它得到的还是3个实例对象，并没有受到影响。
print(c3.get_count()) # 该类一共实例化了 3 个对象
```

- 这里我们也可以直接使用类名来访问类属性：C.count，
- 但是如果涉及到继承问题，那么使用类方法更方便(有更大的优势)


#### 静态方法

> 静态方法，是不需要进行绑定的

- 使用静态方法，也不用担心对象属性覆盖类属性的问题

静态方法就是放在类里边的函数，**它跟普通函数的区别就是，它可以放到类里面去，在类里边的函数叫方法, 是因为方法需要跟对象进行绑定**。
- 但是函数，却没有绑定的操作, 普通函数，无需绑定（没有绑定的操作）
- 这个静态方法就是让你做到，在类里边去定义一个不需要绑定的函数，创建一个静态方法，使用的装饰器是 `@staticmethod`
- 它不需要任何参数进行绑定
- 像我们**可以通过对象c来访问这个静态方法**
- 也可以**直接通过类名来访问这个静态方法**

> 使用静态方法，我们也可以效仿类方法来做一个统计实例对象数量的demo

```py
class C:
    count = 0
    def __init__(self):
        C.count += 1
    @staticmethod
    def get_count():
        print(f"该类一共实例化了 {C.count} 个对象。")

c1 = C()
c2 = C()
c3 = C()
# 通过实例对象访问 get_count() 这个静态方法
print(c3.get_count()) # 该类一共实例化了 3 个对象。

# 通过类访问 get_count() 这个静态方法
print(C.get_count()) # 该类一共实例化了 3 个对象。
```

1. 使用静态方法，也不用担心这个对象覆盖这个属性的问题
2. 因为，我们是点名了`C.count`去获取这个类的一个属性



#### 类方法和静态方法，怎么选？看应用场景

- 静态方法是不需要进行绑定的，没有参数，类方法有参数，那么没有绑定我们就拿不到这个类，但是可以通过`类名`.`静态方法名称`，
- 使用静态方法，可以避免属性被覆盖的问题，因为我们是点明了：C.count去获取这个类的一个属性


1. 当操作不涉及类属性，或者实例属性引用的时候，使用静态方法比较合适
2. 但如果是像**统计实例对象数量**的这种任务，用类方法来实现, 可能会更好

```py
# 在类的构造函数里面，直接去调用这个self.add()
# 就相当于是对应的类属性的count+=1

class C:
    count = 0
    @classmethod
    def add(cls): # add(cls) 是个类方法
        cls.count += 1 # 这里，就相当于是对应的类属性的count += 1
    def __init__(self):
        self.add()
    @classmethod
    def get_count(cls):
        print(f"该类一共实例化了 {cls.count} 个对象。")
```

> 上面的代码分析

- `__init__()`函数，就是类里面的构造函数，在实例化对象的时候，会自动调用
- 由于是**类方法**，所以它会自动将对应的类给传递进去

1. 当实例化对象发生时，构造函数就会去调用这个对象的`add()`方法，
2. `add()`方法呢，由于是一个类方法，所以它会自动将对应的类给传递进去，那么这里边的cls.count +=1，就相当于是对应的类属性的count +=1，

> 当代码涉及到继承的时候, 实例对象的数量统计就变得稍微复杂了一丢丢, 那么类方法的优势也因此显现出来了

```py
# 在D这个类里，别的代码都不用写，就重新去覆盖一个类属性count就行了
class D(C):
    count = 0

#同样的我们可以再创建一个E也是继承自C的

class E(C): # 当代码涉及到继承的时候, 实例对象的数量统计就变得稍微复杂了一丢丢
    count = 0

c1 = C()
d1, d2 = D(), D()
e1, e2, e3 = E(), E(), E()

print(c1.get_count()) # 该类一共实例化了 1 个对象。
print(d1.get_count()) # 该类一共实例化了 2 个对象。
print(e1.get_count()) # 该类一共实例化了 3 个对象。
```

1. 那么为什么要独立出一个`add()`类方法呢？这样做的好处显然就是为了实现自动化
2. 我们让构造函数去调用`add()`类方法，那么**我们就不用管它是子类还是父类，让构造函数自动调用add()这个类方法**，
3. **谁去调用，谁就会自动把对应的类给传递进去**，那么递增的也就是该类对应的count类属性，
4. 所以我们要做的就是在继承的时候，覆盖一下对应类的count属性就可以了，就可以轻松的实现各个类统计，各个类实例的这个对象(类比，谁调用，this 指向谁)


### 描述符

描述符，无论前面讲过的这个`property()`函数也好，类方法、静态方法也罢，它们背后的实现技术都是依赖于描述符的

- `__get__(self, instance, owner=None)`
- `__set__(self, instance, value)`
- `__delete__(self, instance)`

---

#### 方法解析
| 方法 | 作用 | 参数说明 |
|------|------|----------|
| `__get__(self, instance, owner=None)` | 获取属性时调用，返回属性的值 | - `self`：描述器实例<br>- `instance`：被访问属性的类实例<br>- `owner`：类本身（可选） |
| `__set__(self, instance, value)` | 设置属性时调用，处理赋值逻辑 | - `self`：描述器实例<br>- `instance`：被赋值的类实例<br>- `value`：要设置的属性值 |
| `__delete__(self, instance)` | 删除属性时调用，处理删除逻辑 | - `self`：描述器实例<br>- `instance`：被删除属性的类实例 |

---

> 只要是实现了，`__get__()`, `__set__()`, `__delete__()`, 这3个钟的任何一个或多个方法的类，那么这个类就叫做描述符。


- 注意： 不要跟`__del__()` 这个魔法方法混淆了

---


#### 示例一:

```py
class D:
    def __get__(self, instance, owner):
        print(f"get\nself -> {self}\ninstance -> {instance}\nowner -> {owner}")

    def __set__(self, instance, value):
        print(f"set\nself -> {self}\ninstance -> {instance}\nvalue -> {value}")

    def __delete__(self, instance):
        print(f"delete\nself -> {self}\ninstance -> {instance}")

# 怎么启用D这个描述符呢？
# 将它的实例化对象赋值给想要管理的属性就可以了
# usage

class MyClass: # 在另一个类里面
    attr = D()  # 把上面的这个描述符的实例对象，赋值给这个想要被管理的属性

obj = MyClass()
obj.attr       # 触发 __get__
obj.attr = 250 # 触发 __set__
del obj.attr   # 触发 __delete__
```

#### 功能解析

这是一个完整的描述器类实现，用于**跟踪属性的读取、赋值与删除操作**：

1.  **`__get__`**：当访问被描述器绑定的属性时触发，打印自身、实例和类的信息。
2.  **`__set__`**：当为被描述器绑定的属性赋值时触发，打印自身、实例和赋值内容。
3.  **`__delete__`**：当删除被描述器绑定的属性时触发，打印自身和实例的信息。



#### 示例二：
```python
class Descriptor:
    def __get__(self, instance, owner):
        return f"获取属性: {instance._value}"
    
    def __set__(self, instance, value):
        if not isinstance(value, int):
            raise ValueError("值必须是整数")
        instance._value = value
    
    def __delete__(self, instance):
        del instance._value

class MyClass:
    attr = Descriptor()

obj = MyClass()
obj.attr = 250    # 调用 __set__
print(obj.attr)   # 调用 __get__ → 输出“获取属性: 250”
del obj.attr      # 调用 __delete__
```

