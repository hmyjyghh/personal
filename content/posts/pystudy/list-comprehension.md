## 列表推导式

> 它的功能异常强大, **且列表推导式的效率比循环语句**要快上一倍左右的效率

**列表推导式在Python 解释器里面，是以更快的C语言的速度来运行的**

### 格式有哪些

- 不带if 条件的: `[expression for target in iterable]`
- 带if 条件的(用于筛选): `[expression for target in iterable if condition]`
- 更为复杂的：列表推导式, 那就是嵌套

```Text
[expression for target1 in iterable1
            for target2 in iterable2
                    ...
            for targetN in iterableN]
```

- 列表推导式的终极语法

```Text
[expression for target1 in iterable1 if condition1
            for target2 in iterable2 if condition2
                    ...
            for targetN in iterableN if conditionN]
```

### usage

#### eg: 如何将列表中的每一个元素的值，都变成原来的2倍

```py
nums = [1,2,3]

new_nums = [x*2 for x in nums]

print(new_nums) # [2, 4, 6]

x = [i for i in range(10)] # 那么每一个迭代，将数值存放到一个叫 i 的变量里面去, 但这个i还不是最终存放到列表里面的元素, 是最终由for语句左侧的这个表达式来决定的, 也就是这里面的 `x = [i for`

print(x) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


y = [c * 2 for c in 'hmyjy']

print(y) # ['hh', 'mm', 'yy', 'jj', 'yy'], 乘法：是指重复某个项

# 对最左侧的表达式，使用ord 函数
# ord 函数: 将单个字符串转换为对应的编码
code = [ord(c) for c in 'hmyjy']
print(code) # [104, 109, 121, 106, 121]

# 嵌套列表
matrix = [[1,2,3],[4,5,6],[7,8,9]]

col2 = [e[1] for e in matrix]

print(col2) # [2, 5, 8]

# 输出二维矩阵的对角线的list
diag = [matrix[i][i] for i in range(len(matrix))]

print(diag) # [1, 5, 9]
```


### 列表推导式，在有if 条件判断的情况下，执行顺序是什么，分为3部分，执行顺序

> 带if条件的列表推导式的**执行顺序**

- 顺序就是，先执行for 语句
- 再执行if语句
- 最后才执行左侧的表达式

![带if条件的列表推导式的执行顺序](/assets/images/python/list-1.png)

```py
even = [e for e in range(10) if e % 2 == 0]

print(even) # [0, 2, 4, 6, 8]

# 上面提到的执行顺序，还可以通过代码示例，来验证
# eg: 根据输出结果，可以推断，先执行右侧的 if 条件，取出了偶数，再去执行了左侧表达式里的+1
even = [e + 1 for e in range(10) if e % 2 == 0]

print(even) # [1, 3, 5, 7, 9]
```

#### 示例二: 实现筛选出，字符开头是F的元素
```py
words = ["Great", "Hmyjy","Brilliant","Excellent", "Fantistic"]
fwords = [w for w in words if w[0] == 'F']

print(fwords) # ['Hmyjy', 'Fantistic']
```


### 带嵌套的列表推导式，复杂点的

```py
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

flatten = [col for row in matrix for col in row]

# 得到展平后的结果
print(flatten) # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 等价于，如下for 循环实现
flatten = []

for row in matrix:
    for col in row: # 内层循环，是放在列表推导式中的后面，
        flatten.append(col)

# 得到展平后的结果
print(flatten)
```
> 内层循环，是放在列表推导式中的后面，见下图所示

![列表推导式中嵌套的for 循环](/assets/images/python/list-2.png)

### 带嵌套的列表推导式，示例二

```py
x_y_list = [x + y for x in 'hmyjy' for y in 'HMYJY']

print(x_y_list) # ['hH', 'hM', 'hY', 'hJ', 'hY', 'mH', 'mM', 'mY', 'mJ', 'mY', 'yH', 'yM', 'yY', 'yJ', 'yY', 'jH', 'jM', 'jY', 'jJ', 'jY', 'yH', 'yM', 'yY', 'yJ', 'yY']
```

### 列表推导式的终极用法
```py
hard_list = [[x, y] for x in range(10) if x % 2 == 0 for y in range(10) if y % 3 == 0]

print(hard_list) # [[0, 0], [0, 3], [0, 6], [0, 9], [2, 0], [2, 3], [2, 6], [2, 9], [4, 0], [4, 3], [4, 6], [4, 9], [6, 0], [6, 3], [6, 6], [6, 9], [8, 0], [8, 3], [8, 6], [8, 9]]

# 等价于如下的for 循环写法
for x in range(10):
    if (x % 2) == 0:
        for y in range(10):
            if (y % 3) == 0:
                hard_list.append([x, y])
print(hard_list) # [[0, 0], [0, 3], [0, 6], [0, 9], [2, 0], [2, 3], [2, 6], [2, 9], [4, 0], [4, 3], [4, 6], [4, 9], [6, 0], [6, 3], [6, 6], [6, 9], [8, 0], [8, 3], [8, 6], [8, 9]]
```

### 回顾之前，乘法阶段遇到的问题

```py
# 这种写法，内部嵌套的列表，不是3个独立的列表
# 是对同一个列表的3次引用而已
list3_B = [[0] * 3] * 3

# 改用列表推导式的写法, 完美解决嵌套内部的列表，不是独立列表的问题
# 列表推导式实现嵌套列表
B = [[0] * 3 for e in range(3)]

B[1][1] = 6

print(B) # [[0, 0, 0], [0, 6, 0], [0, 0, 0]]
```

### KISS 原则

- Keep It Simple & Stupid， 简洁胜于复杂
- 不要写的过于复杂，免得代码复杂性过高，可读性低，不好维护
- 如果使用了过分复杂的列表推导式，后期的阅读和维护成本太高

































## for 循环，通过迭代来逐个修改原列表中的元素

> 去和使用 列表推导式，一行代码实现这个功能，做个对比

```py
a = [1,2,3,4,5]

for i in range(len(a)):
    a[i] = a[i] * 2

print(a) # [2, 4, 6, 8, 10]

# 使用列表推导式实现, 且，列表推导式是直接创建一个新的列表
a = [e * 2 for e in a]
```