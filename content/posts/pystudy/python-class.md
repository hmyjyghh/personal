## 类与对象

- OOP(Object-Oriented Programming): 面向对象编程
- 面向对象的主要思想: 也是一种代码封装的方法

### 使用class 关键字定义一个类

> 创建步骤

1. 首先需要创建一个类
2. 再通过类，创建实际的对象(可以类比构造函数，也可以类比模具，先有模具，再进行批量生产。)

- 类名，首字母要大写
- 对象 = 属性 + 方法

```py
class FunA():
    name = "test"
    age = 18

    def getName(self):
        print(f"我的名字是: {self.name}")
    
    def getAge(self):
        print(f"我的年龄是: {self.age}")

p1 = FunA()
p2 = FunA()

print(p1.getName())

# 修改p1 的name 属性，看下，是否会影响p2
p1.name = "hmyjy"
print(p1.getName())
print(p2.getName(), "p2")

# 我的名字是: hmyjy
# None
# 我的名字是: test
# None p2

# 事实证明，每个实例都是单独的引用，不会相互影响
```


### 类的继承

```py
class A:
    name = 'hmyjy'
    
    def hello(self):
        print('hello, hmyjy~')


class B(A):
    pass


b1 = B()

print(b1) # <__main__.B object at 0x0000023364DF70E0>
print(b1.name) # hmyjy
print(b1.hello()) 
# hello, hmyjy~
# None # 因为函数里，没有写返回值
```

### 多重继承

> 也就是一个子类，可以同时继承多个父类

```py
class A:
    name = 'hmyjy'
    
    def hello(self):
        print('hello, hmyjy~')


class B:
    name = "happy year"
    y = 520

    def hello(self):
        print("hello, new year")


class C(A, B):
    pass

c1 = C()

print(c1.name) # hmyjy
print(c1.hello())
# hello, hmyjy~
# None
```

> 通过上面的示例，可以发现

- 继承多个类，**可见访问顺序是从左到右**，如果在A这个父类里，找到了，则不会再去B类里找
- 什么时候会去B类里找呢？eg: print(c1.y), **只有在当前类(C这个类)找不到了，然后左侧的父类A也没找到**, 才会去父类B中寻找, 从B类里，找到y的值
- 因为**A类里面没有y**, 所以会去**B类**里找
- 

### 组合

- 花园和动物之间，并不是从属关系, 没有谁属于谁的说法
- 这种时候就应该**使用组合**，而不是继承
- 做法，就是**直接将相关的实例放到花园的类里边**就可以了

```py
# 海龟类
class Turtle: 
    def say(self): 
        print("不积跬步，无以至千里！")

class Cat: 
    def say(self): 
        print("喵喵喵~")

class Dog: 
    def say(self): 
        print("哟吼，我是一只小狗~")

# 定义一个花园，既有海龟，又有小猫，还有小狗
class Garden: 
    t = Turtle() 
    c = Cat() 
    d = Dog() 
    def say(self): # 这个self 其实就是实例对象本身
        self.t.say() # 要使用self, 类比：this.name
        self.c.say()
        self.d.say()

g = Garden() # 这个g 就是self
g.say()
# 不积跬步，无以至千里！
# 喵喵喵~
# 哟吼，我是一只小狗~
```

### self 的作用

- 就是**绑定**, 就是实例对象跟类的方法进行绑定
- 因为类的实例对象，可以有千千万
- 但这些实例对象却是共享类里面的方法，所以将实例对象作为参数传递进去(也就是self), 进而实现绑定

```py
class C:
    def get_self(self):
        print(self)

c1 = C()

# 下面2行，效果一样，所以无需额外再传实例对象
c1.get_self()
c1.get_self(c1) # 这里会报错TypeError: C.get_self() takes 1 positional argument but 2 were given

# 实例的属性，可以是自己的
# 实例对象的内省能力

c1.x = 520

print(c1.__dict__) # 输出的是字典形式: {'x': 520}
# 通过字典的形式，来保存它的属性以及属性对应的值，也就是key:value
```

#### 方法是大家的，属性是自己的

```py
class C:
    def set_x(self, v):
        self.x = v # 这个操作，等价于: c1.x = v, 因为self 就是实例对象本身
        # self 和 实例化对象:c1, 已经进行了绑定，python 里面所谓的绑定，就是这样

c1 = C()

c1.set_x(666)
print(c1.x) # 666
print(c1.__dict__) # {'x': 666}

# 在类C里，定义一个 x 变量呢，会怎么样
class C:
    x = 100
    def set_x(self, v):
        x = v

c2 = C()

c2.set_x(520)

print(c2.x) # 输出的是100, 而不是520
# 因为 x = v的操作，只是在set_x()函数的内部，创建了一个局部变量x, 然后把它的值赋值为:520
# 它和类和对象的 x 属性都是没有关系的
# 如果我们通过类对其属性进行修改，

C.x # 这是类的x属性
c2.x # 这是实例对象的x属性


class C:
    x = 100
    def set_x(self, v):
        x = v

c2 = C()

c2.set_x(520)

# print(c2.x) # 输出的是100, 而不是520
# print(C.x)
print(c2.__dict__) # {}, 实例对象没有x 属性，
print(C.__dict__) # 父类有，python 会一层一层往上找，直到真的没有，才会引发异常
print(c2.y) # AttributeError: 'C' object has no attribute 'y'
```

**特别注意:**

- 对于`C.x = 520`，这种直接通过类，来修改类属性的操作，是不建议的写法。
- 所有从这个类生成的实例对象，都共享着这个属性，如果直接通过类去修改属性，则会影响全部的实例对象

### 定义一个什么都没有的类

```py
class C:
    pass
# 第一种，直接把 C这个类，当字典使用
C.x = "hmyjy"
C.y = 520

print(C) # <class '__main__.C'>
print(C.__dict__)

# 还是建议，实例化一个对象后，再当字典使用
c = C()
# 此时c就是个对象，可以直接用 .
c.x = "hmyjy"
c.y = 520
print(c.__dict__) # {'x': 'hmyjy', 'y': 520}
```

- 类和对象的属性，就是通过字典的形式存放的
- 使用类来表示映射，好像还更方便一点，因为字典里，要用`[prop]`的写法
- 这种写法，是通过`空类`生成的实例，来模拟字典
- 先实例化对象，再去当字典使用
- 面向对象其实是一种高级的编程思想

### 类相关知识点

1. class B(A):, 括号里面指定它要继承的父类A
2. class B(A):, 代表这个类B就是继承自类A的
3. 如果类B里面，存在跟类A一样的属性和方法，会是：子类覆盖B类，**同局部变量和全局变量的这种覆盖**
4. 判断一个对象是否属于某个类: isinstance()函数
5. isinstance()函数, 是一个BIF

```py
print(isinstance(b, B)) # True
print(isinstance(b, A)) # True
```

6. issubclass()函数, 是用于检测一个类是否为某个类的子类

```py
print(issubclass(A, B)) # False
print(issubclass(B, A)) # True
```


#### 封装

1. 封装就是：在创建对象之前，将相关的属性和方法打包到一起
2. 然后通过类来生成响应的对象
3. 面向对象编程的三个基本特征： 封装、继承、多态


#### 继承

1. 它可以使用现有类的所有功能, 并在无需重新编写代码的情况下,对这些功能进行扩展
2. 通过继承创建的新类，我们称之为子类, 而被继承的类，我们称之为父类(基类或者超类)


### 类里面的self

- 原来传递给方法的就是实例对象本身
- 因为同一个类它是可以生成无数个对象的
- 那么当我们在调用类里边的一个方法的时候
- Python 如何知道到底是哪个対象在调用呢, 就是通过这个`self 参数`传递的信息, 所以类中的每一个方法，默认的第一个参数都是 `self`

### self 是什么？

1. 为什么将一个函数放到类里边，就必须要加上self 参数才行呢
2. if def 函数里，不写self, 会发生什么? 会引发一个TypeError 异常
3. hello() 这个方法定义的时候，是不需要参数的，但是`c1.hello()`调用的时候，硬塞了一个参数给它
4. 这个塞的参数就是`c1这个实例对象`, 可以在`def hello():` 里，打印下self

```py
class C:
	def hello():
		print(self) # 这个其实就是类C的实例对象: c1
		return '666'

c1 = C()
c1.hello() # 会报错，会引发一个TypeError 异常，
```

### 各种类的实例对象

```py
x = 520
type(x) # <class 'int'>, 这就是一个整数类的实例对象

y = 'Hmyjy'
type(y) # <class 'str'>, y 就是一个str类的实例对象

# 同理，列表、元组、集合， 可以看它们的构造函数
# 可以使用 help() 函数, 看它们的构造函数

# 查看列表的构造函数
help(list)

# 查看元组的构造函数
help(tuple)

# 查看集合的构造函数
help(set)
```


### 构造函数

- 可以通过参数，来进行个性化定制
- 在定义类的时候，同时定义一个构造函数: `__init__(self)`

```py
class A:
    def __init__(self):
        pass
```

- 在实例化对象的时候，传入2个参数，将这2个参数的值，绑定回实例对象
- `self.x` 是绑定到实例对象里边的x 属性， 等号右边的 x 是传进来的参数，给实例对象里面的x属性赋值

```py
class C:
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

#### 加入其他方法

```py
class C:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def add(self):
        return self.x + self.y
    
    def mul(self):
        return self.x * self.y


c1 = C(3, 6)

print(c1.add(), c1.mul()) # 9 18
print(c1.__dict__) # {'x': 3, 'y': 6}
```

### 重写

- 如果对于父类的某个属性，或某个方法不满意的话，就可以**重写一个同名的属性** 或者 **方法** 对其进行覆盖。
- 这种，我们就称之为：子类对父类的重写。

```py
class C:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def add(self):
        return self.x + self.y
    
    def mul(self):
        return self.x * self.y


class D(C):
```


#### 重写示例二

- `C.__init__(x, y)`, 这种通过类名直接调用类里面的方法的做法，我们就称之为：**调用未绑定的父类方法**
- 直接调用**未绑定的父类方法**，是一种不太建议的做法，因为，有些情况下会造成：钻石继承的问题。

```py
class C:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def add(self):
        return self.x + self.y
    
    def mul(self):
        return self.x * self.y


class D(C):
    def __init__(self, x, y, z):
        # 调用父类C的__init__方法，初始化x和y属性, 也可以写为: C.__init__(x, y)
        super().__init__(x, y) # 这样写，我们就不用再去写 self.x = x, 我们直接用C类的构造函数
    # 将add 和 mul 方法也改写一下  
    def add(self):
        return C.add(self) + self.z # 直接调用类C的方法
    
    def mul(self):
        return C.mul(self) * self.z
```

### 钻石继承

```py
class A:
    def __init__(self):
        print('hello I am A ~')
        
        
class B1(A):
    def __init__(self):
        # 这里我们先调用未绑定的父类A的 __init__() 方法
        A.__init__(self)
        print('hello I am B1 ~')

class B2(A):
    def __init__(self):
        # 这里我们先调用未绑定的父类A的 __init__() 方法
        A.__init__(self)
        print('hello I am B2 ~')

# 类C的话，同时继承了B1 和 B2
class C(B1, B2):
    def __init__(self):
        # 这里我们先调用未绑定的父类B1 和 B2 的 __init__() 方法
        B1.__init__(self)
        B2.__init__(self)
        print('hello I am C ~')

c1 = C() # hello I am A ~, 会调用两次，可以去联想js 里面，构造函数继承的几种方式里，也是多次调用
# hello I am A ~
# hello I am B1 ~
# hello I am A ~
# hello I am B2 ~
# hello I am C ~
```

- 类C, 就是达到了钻石继承的条件了
  - 类C是同时继承类B1 和 类B2 的, 类B1和类B2 又是继承自类A的
  - 所以当我们类C，去调用类B1和类B2的构造函数的时候，类A的构造函数也会被跟着调用两次, B1 一次， B2一次

![钻石继承](/assets/images/python/function/extends.jpg)

> 钻石继承详解

1. 钻石继承，我们只希望调用一次，程序的话，要精准, 不能说重复调用2次，这种是不严谨的
2. 解决办法，就是调用super()函数
3. super()函数，能够在父类中搜索指定的方法，并自动绑定好self 参数
4. 类A，不用改
5. 直接修改B1 和 B2, B1 里面，就不通过这个未绑定的父类的方法来调用了, 直接调用super() 函数就好了
A.init(self) 这里 修改为使用: super().__init__(self), 因为上面有写清继承关系
因为B1 是继承自A的，所以它会自动去搜寻父类，super().__init__(self) 这里面的 self 也不用显示的传进去了
super().__init__(), super() 函数，会帮你解决这个问题。

- 使用super() 函数，类C里面，也不用再写 B1.init(self) 和 B2.init(self) 了， 直接写`super().__init__()`, 它自己就会去遍历，继承了哪些父类
- 修改了之后，再来实例化c, 就不会重复了
- 也就是说，只要使用 `super() 函数`去查找父类的方法，它就会自动按照这个`MRO`顺序，去搜索父类的相关方法，并且**自动避免重复调用的问题**。

### MRO 顺序是什么？

- 多继承里面，如果出现同名的属性或方法, Python会有一个明确的一个查找覆盖顺序, 这个顺序有一个官方术语叫做`MRO`
- 英文全称: `Method Resolution Order`, 译为: 方法解析顺序

> 要查找一个类的MRO有两种方法

1. `mro() `方法,
2. mro属性, 也就是：`__mro__`

```py
class A:
    def getName(self, name):
        self.name = name
class B:
    def getName(self, age):
        self.age = age

class C(A, B):
    pass

c = C()

print(C.mro()) # [<class '__main__.C'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>]

# 之所以会出现object，是因为 object 是所有类的基类，它也会被隐式的继承
```

- mro()

```py
class A:
    def __init__(self):
        print('hello I am A ~')
        
        
class B1(A):
    def __init__(self):
        # 这里我们先调用未绑定的父类A的 __init__() 方法
        A.__init__(self)
        print('hello I am B1 ~')

print(B1.mro()) # [<class '__main__.B1'>, <class '__main__.A'>, <class 'object'>]
print(B1.__mro__) # (<class '__main__.B1'>, <class '__main__.A'>, <class 'object'>)
```

- `mro()` 返回的是list 格式的
- `__mro__` 返回的是元组格式的
- `(<class '__main__.B1'>, <class '__main__.A'>, <class 'object'>)`, 这个就是类的方法的解析顺序


### super()函数

- super() 这么优秀，官方也极力推荐，但这里面有些坑, 要注意
- 因为super()函数, 也是依赖于MRO 顺序的, 导致`super()`函数常常不能如大家预期的那样去工作

> 扩展阅读，在使用super()函数的时候，如果遇到一些问题，可以去搜索，找寻原因

#### 一、高频遇到的`super()`使用坑点

1. 误以为super()一定调用 “父类”，实则调用 MRO 中的下一个类

```py
class A:
    def func(self):
        print("A.func")

class B(A):
    def func(self):
        print("B.func")
        super().func()  # 预期调用A.func，单继承下确实如此

class C(A):
    def func(self):
        print("C.func")
        super().func()

class D(B, C):
    def func(self):
        print("D.func")
        super().func()  # 直觉上以为调用B的父类A，实际不是

# 查看D的MRO：D -> B -> C -> A -> object
print(D.__mro__)
# 执行代码
d = D()
d.func()
"""
输出（和直觉不符）：
D.func
B.func
C.func  # super()跳到了C，而非A
A.func
"""

# 个人分析
"""
1. 类B里， # 预期调用A.func，单继承下确实如此
2. 但是，D的MRO：D -> B -> C -> A -> object
3. 所以，类D里面， super().func()  # 直觉上以为调用B的父类A，实际不是(super()跳到了C，而非A)
4. 严格根据MRO顺序：D -> B -> C -> A -> object，来看调用顺序(print 输出的结果)
"""
```

**注意类才有，mro() 和  __mro__ 属性，用一个类实例化出来的对象，没有.**(可在IDE里，输入，看代码提示，即可知道)

### Mixin及案例源码剖析

- 前面学了多继承，就不得不提到这个: Mixin的概念
- 也就是`Mix-in`, 混入
- `Mix-in` 其实是一种设计模式，
- 所谓设计模式，就是利用编程语言已有的特性，针对面向对象开发过程中反复出现的问题，而设计出来的解决方案
- 学习设计模式，就是像：学会打组合拳，将所学的语法，组合起来使用


```py
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def say(self):
        print(f"我叫{self.name}, 年龄是:{self.age}")
        
        
class Pig(Animal):
    def special(self):
        print("我的特殊技能是会拱大白菜~")

p = Pig("一头小猪", 6)
print(p.say())
print(p.special())

# 思考，在不修改原有类的代码的这个结构的前提下，添加其他方法，比如这个小猪会"飞"
# 方案1：可以使用继承
# 方案2: 应该就是使用Mixin
```


#### 有难度的例子，好好理解

```py
class Displayer:
    def display(self, message):
        print(message)
    
class LoggerMixin:
    def log(self, message, filename='logfile.txt'):
        # 以追加模式打开文件：
        # 这个方法的功能，就是创建一个文件，并将这个message追加保存到文件中
        with open(filename, "a") as f:
            f.write(message)
    
    def display(self, message):
        super().display(message)
        self.log(message)
    
    
class MySubClass(LoggerMixin, Displayer):
    def log(self, message):
        super().log(message, filename='logfile.txt')
        
subclass = MySubClass()

subclass.display("First append.")
```

> 对这个例子的解析，这个例子很值得研究，很有意思

1. 首先呢，类MySubClass()，初始化了一个实例对象: subclass
2. 然后，subclass 调用display()方法, 参数是："First append."
3. 那么，这个调用的display()方法是谁的，首先不可能是自己的，因为`类MySubClass()`并没有实现这个方法
4. 所以我们要去从父类里面(LoggerMixin, Displayer)查找，它的父类有2个，一个是：LoggerMixin类， 一个是: Displayer类
5. 根据**先左后右**的原则，Python会去类LoggerMixin中去查找这个display()方法
6. 找到了之后，我们发现，**类LoggerMixin**里面的这个display()方法, 是带了一个message参数，且看，display()方法实现了第一句就是`super().display(message)`，`super()`函数呢，**就会去父类里边查找对应的方法是不是**
7. 那么这个类LoggerMixin的父类是谁呢? 它没有写父类，那默认就是 object类，任何类它都是object的一个子类
8. 但是object呢，但是object作为一个总的基类, 是不可能会有display()这种方法的，那怎么办呢
9. 其实这里就涉及到 MRO 顺序的问题，我们来看下 **类MySubClass** 的MRO 顺序
10. `(<class '__main__.MySubClass'>, <class '__main__.LoggerMixin'>, <class '__main__.Displayer'>, <class 'object'>)`
11. 因为super()函数是严重依赖MRO顺序的，最后才去找 object, 一层层往上找到的
12. 所以，在LoggerMixin里面，display()方法调用super() 函数，它会先去类Displayer中查找，**而不是object**
13. 所以，LoggerMixin类里面的display()方法调用`super() 函数`, 其实就是去调用类Displayer里面的display()方法
14. 接下来，就是：self.log(message), 新的问题，这个log() 方法是谁的呢，这个方法呢，取决于self
15. **self 其实就是subclass这个对象本身**, 之前学到的绑定，然后这个对象是来自于MySubClass的， 
16. 类MySubClass() 里面，刚好就有一个log()方法，**那就是去执行类MySubClass() 里面的log()方法**，仔细看，这个log() 方法里，又调用了**super()函数**
17. **super()函数**呢，会自动去父类里面查找对应的方法， 根据MRO顺序，也就是：类LoggerMixin 里面的log() 方法
18. 然后呢，类LoggerMixin 里面的log() 方法的功能就是：创建一个文件，并将这个message追加保存到文件中，还有个默认参数: filename

**如果看到类的名称中，包含Mixin，那么一般它是为了添加某个功能而后期插上去的**，也就是混入，在不改变原有代码结构的基础上，增加一些额外的功能。

- object作为一个总的基类, 
- 万物的根源应该就是一个尽可能简单的东西

![super()函数严重依赖MRO顺序](/assets/images/python/function/MRO.png)

### 多态和鸭子类型

#### 多态

> 它是指同一个运算符、函数或对象， 在不同的场景下具有不同的作用效果这么一个技能， 加号和乘号运算符在Python中被广泛使用，它们并非只是单一的用途

1. 当两边都是数字，它们执行的是算术运算
2. 两边都是字符串，它得到的就是字符串的一个拼接
3. 左边是字符串， 乘以一个数字，得到的是重复的一个效果，代表字符串被重复拷贝了

```py
print("演示运算符的多态", "="*6)
print("两边都是数字", 6 + 3)
print("两边都是字符串", "I Love" + "Hmyjy .")
print("左边是字符串，右边是数字", "Hm"*3) # 左边是字符串，乘以一个数字，得到的是重复的效果，代表字符串被重复拷贝了.
print("左边是数字，右边是字符串呢", 3 * "Hm") # 同上

"""
演示运算符的多态 ======
两边都是数字 9
两边都是字符串 I LoveHmyjy .
左边是字符串，右边是数字 HmHmHm
左边是数字，右边是字符串呢 HmHmHm
"""
```

- 这就是运算符的多态

2. python 有一些函数，也是支持多态的

- `len()` 函数也是支持多态的
- 多态：根据不同的对象，执行不同的操作

```py
len("Hmyjy") # 得到的就是这个字符串对象的字符的个数
len([1,2,3,4,5,6])
len({name:"Hmyjy", age:18})
```

3. 进一步的，有关类继承的多态

- 允许我们，在子类中定义和父类同名的方法，**重写就是实现类继承的多态**。

```py
class Shape:
    def __init__(self, name):
        self.name = name
    def area(self):
        pass

class Square(Shape):
    def __init__(self, length):
        super().__init__("正方形")
        self.length = length
    def area(self):
        return self.length * self.length

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("圆形")
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius

class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__("三角形")
        self.base = base
        self.height = height
    def area(self):
        return self.base * self.height / 2

s = Square(5)
c = Circle(6)
t = Triangle(3, 4)
print(s.name, c.name, t.name) # 正方形 圆形 三角形
print(s.area(), c.area(), t.area()) # 25 113.03999999999999 6.0
```

- 正方形、圆形、三角形，都继承自Shape 类，但是它们又都重写了__init__() 函数 和 area() 函数，这个就是**多态的体现**。

> 我们再来看看自定义函数是如何实现多态接口的

- 多态的功效
- 当我们给函数**传递不同的实例对象**的时候, 此时这个自定义函数animal(), **就具有多态性了**。
- 该函数接收不同的对象作为参数, 并且不检查其类型的情况下执行它的方法

```py
class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def intro(self):
        print(f"我是一只沙雕猫咪，我叫{self.name}，今年{self.age}岁~")
    def say(self):
        print("mua~")

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def intro(self):
        print(f"我是一只小狗，我叫{self.name}，今年{self.age}岁~")
    def say(self):
        print("哟吼~")

class Pig:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def intro(self):
        print(f"我是一只小猪，我叫{self.name}，今年{self.age}岁~")
    def say(self):
        print("oink~")

c = Cat("web", 4)
d = Dog("布布", 7)
p = Pig("大肠", 5)

# 自定义函数
def animal(x):
    x.intro()
    x.say()

# 分别传入c、d、p

animal(c)
animal(d)
animal(p)
"""
我是一只沙雕猫咪，我叫web，今年4岁~
mua~
我是一只小狗，我叫布布，今年7岁~
哟吼~
我是一只小猪，我叫大肠，今年5岁~
oink~
"""
```

#### 多态总结

1. 多态，它是一种特性
2. 由于Python是一门动态语言, 所以，多态本来就是Python自身的一种特性

#### 鸭子类型

1. 在编程中，我们并不会关心对象是什么类型，我们关心的是它的行为是否符合要求，
2. 比如上面提到的`animal()`函数，它不需要关注它这个参数`x`是个什么东西, 
3. 只要这个x里面有intro(), 有say() 这2个方法，它就不会报错
4. 比如，自定义一个自行车类，也可以传入animal() 函数去执行，只要有intro(), 有say() 这2个方法，它就不会报错
5. 不会去管，自行车类初始化的对象，是不是个动物

```py
class Bicycle:
    def intro(self):
        print("我曾经跨过山和大海，也穿过人山人海~")
    def say(self):
        print("都有自行车了，要什么兰博基尼？")

b = Bicycle()
animal(b)

# 我曾经跨过山和大海，也穿过人山人海~
# 都有自行车了，要什么兰博基尼？
```

### 私有变量`__slots__`

> 所谓私有变量，就是指通过某种手段, 使得对象中的属性或方法无法被外部所访问。

- 这其实是一种保护机制
- 那种仅限从一个对象内部才能够访问的"私有变量"并不存在
- 引入了一种叫做name mangling的一个机制, 译为: 名字改编、名称改写或者名称修饰
- 语法：就是在名字的前面加上两个连续的下横线，

```py
```

1. 又定义一个`set_x()`来设置这个私有变量的值
2. 然后再定义一个`get_x()`来获取这个私有变量的值
3. 此时我们是无法直接通过变量名来访问到这个变量的, 既然说私有，那就是**尽可能的避免你从外部去访问**
4. 想要访问__x 这个变量的值，就需要通过指定的接口
5. 比如说这段代码里边的`set_x()`和`get_x()`的这两个方法

```py
class C:
    def __init__(self, x):
        self.__x = x # 前面两个下划线，代表私有变量
    
    def set_x(self, x):
        self.__x = x
    
    def get_x(self):
        print(self.__x)

# 初始化一个实例对象c

c = C(520)

# 此时我们没办法直接访问到__x 属性

# print(c.__x) # AttributeError: 'C' object has no attribute '__x'

# print(c.get_x()) # 520

# 通过set_x() 修改，私有属性的值

c.set_x(666)

print(c.get_x()) # 666

# 我们来看一下c的__dict__ 属性

print(c.__dict__) # {'_C__x': 666}

# 因此我们可以通过c._C__x 来访问 x 变量

print(c._C__x) # 666
```

- 从上面的示例中，我们可以看出：**下横线加上类名再加上变量的名字**(eg: _C__x)，这就是名字改编术，python对私有变量的处理

1. 所以呢，在Python中所谓的"私有变量"，就是把你想要私有的那个变量，程序底层偷偷给改了个名字
2. 而且这个改名是有规律的，同样地，方法名也是同样的道理

- eg: 我们这里要把方法给隐藏起来, 我们可以在它前面**加上两个连续的下横线**

```py
class D:
    def __func(self):
        print("Hello Hmyjy~")

d = D()
# d.__func() # AttributeError: 'D' object has no attribute '__func'. Did you mean: '_D__func'?

# 既然我们知道，私有变量的生成方式，我们就可以通过_D__func， 这种方式来访问
d._D__func() # Hello Hmyjy~
```

#### 延伸点

- 如果我们在对象诞生之后，能否通过，动态添加属性的方式来添加一个"私有变量"呢?
- 我们在后期添加的这个y并不会被名字改编

```py
class C:
    def __init__(self, x):
        self.__x = x # 前面两个下划线，代表私有变量

# 初始化一个实例对象c
c = C(520)
# 给c 动态添加一个属性, c.__y
# 我们在后期添加的这个y并不会被名字改编
c.__y = 666

print(c.__dict__) # {'_C__x': 520, '__y': 666}
```

- 所以，我们得出结论：名字改编是发生在类实例化对象的时候
- 如果，在实际开发中，看到**_单个下横线开头的变量**，
- 或者 **单个下横线结尾的变量_**, 

1. 一般来说，单个下横线开头的变量，是：仅供内部使用的变量，属于约定俗成的命名规则，所以当看到这样的名字我们**就不要随意的去访问它，更不要试图去修改它**。
2. 单个下横线结尾的变量_，像python 里面的特殊关键字, eg: class，轻易不要用，如果非得用，就可以在class后面加个下划线:_

#### 效率提升之道

- 之前有讲过，字典牺牲了空间，换回了效率

1. Python 为了对象的灵活性, 有时候就会牺牲大量的存储空间, 
2. eg: 动态添加属性这个技能, 非常灵活的特性
3. 灵活体现在，拿到一个对象，随便就可以给它动态的添加属性，很简单易用的功能
4. 它背后实现的原理是什么? 

- 是字典，就是我们很熟悉的那个`__dict`属性, 
- 对象的属性通常都是存放在这个`__dict`属性里面的

```py
class C:
    def __init__(self, x):
        self.x = x

c = C(520)
print(c.x) # 520
# 这个 __dict__ 就是存放对象c的这个属性的位置
print(c.__dict__) # {'x': 520}

# 动态的添加一个属性
c.y = 666

# 再来打印, __dict__ 属性
print(c.__dict__) # {'x': 520, 'y': 666}
```

- 我们可以直接通过给字典添加键值对的方式来创建对象的属性
- eg: 我们给这个字典里面不存在的键赋值, 那么它就自动会去创建

```py
c.__dict__['z'] = 999 # 那么它就自动会去创建一个z 属性
# 再来打印, __dict__ 属性
print(c.__dict__) # {'x': 520, 'y': 666, 'z': 999}
```

- 提到了字典，除了强调**字典执行效率非常高**之外，还有就是可以自己扩展阅读：**字典和集合高效背后的玄机**
- **字典和集合在Python中之所以高效**，主要依赖于哈希表（Hash Table） 这一数据结构。用通俗话来讲：其实就是拿空间来换的时间。
- 使用字典除了比较费内存之外，其他都是优点，所以要有所取舍。

```py
# 这里仅举例最简单的示例，需要的时候，可以再查
# eg: 字典的快速查找

# 模拟数据库索引
user_db = {
    1001: {"name": "Alice", "age": 30},
    1002: {"name": "Bob", "age": 25}
}

# 直接通过ID查找：O(1)
user = user_db.get(1001)  # 无需遍历整个数据集
```

- 但是如果一个类设计出来，我们明确知道就只是需要那么固定的几个属性，
- 并且将来也不会有动态添加属性这种功能的需求那么用字典，就会有点浪费
- 那么利用字典来存放属性，这种空间上的牺牲就是纯纯的浪费, 针对这种情况，
- Python专门设计了一个叫做`__slots__`的类属性

### `__slots__`

- 避免了，利用字典来存放，造成的空间上的浪费

```py
class C:
    __slots__ = ["x", "y"]
    def __init__(self, x):
        self.x = x

c = C(250)
print(c.x)
c.y = 520
print(c.y)
c.z = 666 # AttributeError: 'C' object has no attribute 'z' and no __dict__ for setting new attributes
```
- 这种限制，不仅体现在动态添加属性上，
- 如果我们在类的内部想要创建一个__slots__不包含的属性，也是不被允许的
- 我们来看一下，在类的内部，能不能打破这个枷锁啊

```py
class D:
    __slots__ = ["x", "y"]
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

# 实例化一个对象，直接就报错了
d = D(3,4,5) # TypeError: D.__init__() missing 3 required positional arguments: 'x', 'y', and 'z'

# __slots__ 只允许了'x'和'y'这两个属性名, 没有z
```

- 因为使用了`__slots__`属性, 对象就会划分一个固定大小的空间来存放指定的属性, 这个时候，`__dict__`属性也就不需要了
- 因此，空间也就节约了出来，不要小看这些改动点
- 国外的一个程序员, 仅仅由于是将类的这三个属性, 把它放到`__slots__` 属性里面去
- 效果就是立竿见影的, Saving 9 GB of RAM with Python's(节省了，9GB的内存空间)

```py
class Image(object):
    def __init__(self, id, caption, url):
        self.id = id
        self.caption = caption
        self.url = url
        self._setup()

# ... other methods ...

# 将类的构造函数中的3个属性: id, caption, url, 放到`__slots__` 属性里面去
class Image(object):
    slots = ['id', 'Caption', 'url']
    def __init__(self, id, caption, url):
        self.id = id
        self.caption = caption
        self.url = url
        self._setup()

# ... other methods ...
```

- 但是使用`__slots__`属性的副作用，是相当明显的
- 要以牺牲Python动态语言的灵活性作为前提，
- 使用了`__slots__`属性就没办法再拥有**动态添加属性的功能了**
- 但是实际开发里，却又可以利用这个副作用来限制类属性的滥用

> 反思：知道的越多，方法越多，要多学习技术点，提升技能。

#### 需要注意

- 继承自父类的`__slots__`属性是不会在子类中生效的
- Python只会关注各个具体的类中定义的`__slots__`属性

```py

```

- 但是这个`__slots__`属性是类C的

```py
class C:
    __slots__ = ["x", "y"]
    def __init__(self, x):
        self.x = x


# 类C里面，使用了__slots__属性

# 定义一个类E, 继承C

class E(C):
    pass

# 实例化一个对象
e = E(660)
e.y = 520

print(e.x)
print(e.y)

# 因为E是继承自C的，所以C能做的e也能做
# 然后我们看一下，动态的添加一个slots，因为C里面，我们这个类C的__slots__属性里，设置了 x 和 y
# 那我们给e动态的添加一个z, 

e.z = 999 # 也是可以的

# 我们再看一下e.__slots__
print(e.__slots__) # ['x', 'y']
# 虽然e有__slots__，但是这个__slots__是类C的， 这个是继承下来的
# 但它同时呢也会拥有一个__dict__属性

# 我们新添加的'z': 999就放到了这个__dict__属性里面
print(e.__dict__) # {'z': 999}, 且__dict__属性里，只会存放z, 并不会存放 x 和 y
```

- 因此，继承自父类的`__slots__`属性, **是不会在子类中生效的**, 子类依旧可以动态地添加属性
- Python只关注 **各个具体类中定义的__slots__** 属性


### 类和对象

> 类和对象其实就是模拟现实世界的设计, 代码的封装就会上升到一个新的高度

