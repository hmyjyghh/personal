## 数据类型

### 1. 简单数据类型

- 数字（Number）、字符串（String）、布尔值（Boolean）、空值（None）

- 相关场景

```py
temp = input("请任意输入一个值:")

guess = int(temp)
```

### 2. 复杂数据类型

- 列表（List）、元组（Tuple）、字典（Dictionary）、集合（Set）

### 3. 简单的示例列举

```py
# list 里，可添加任意类型
list = ['123', 46, 'str']

# 元组（Tuple）
tuple = ('123', 46, 'str')

# 字典（Dictionary）
dict = {'name': '张三', 'age': 18}
```

### 特别注意：

- 元组的元素不能修改
- `List` 和 `元组`: **里面的元素类型可以不一样**
- 字典：它是一个无序的键(key) : 值(value) 的集合。

## 短路逻辑

短路逻辑的核心思想: **从左往右, 只有当第一个操作数的值无法确定逻辑运算的结果时, 才对第二个操作数进行求值。**

**大白话解释**: 没有必要将最终的结果判断完再输出，更高效率的方法是：**直接把影响结果的关键值给吐出来**。

```py
0 and 3 # 0， 这种示例，直接吐0，因为：and 是必须2边同时成立，才为true, 一方为假， 直接吐结果
```

## 常用的运算符

1. and: 左右两个操作数的真值测试结果只有同时为 True

```py
3 and 4 # 4, 还要继续判断右边的布尔类型值才能够得出最后的结果
```

2. or

```py
# python 中的 短路逻辑， 主打的一个就是：快速输出
3 or 4 # 3

# python 中的 短路逻辑
0 or False # False
```

3. not

> **比较运算符**的优先级，会比 not、and、or 的还要高

```py
# 会先将 1 < 2 进行比较运算符的计算， 再去 not
not 1 < 2 # not True, 所以输出结果为 False

# not > and > or
0 or 1 and not 2

# 拆解为
0 or 1 and False

# 再拆解为
0 or False
```

4. 0 的真值测试结果是 False, if (0): false

```py
3 and 4 # 4

3 or 4 # 3

0 and 3 # 0

0 or 4 # 4
```

## 运算符优先级

> 规则: 先执行**具有较高优先级的运算符**

1. not > and > or (**not 优先级是最高的**)

### 烧脑题目

```py
(not 1) or (0 and 1) or (3 and 4) or (5 and 6) or (7 and 8 and 9) # 4

not 1 or 0 and 1 or 3 and 4 or 5 and 6 or 7 and 8 and 9 # 4
```

### 优先级展示

> python 运算符优先级展示，从低到高, 上面是低的

![python运算符优先级展示，从低到高](/assets/images/python/operate.png)

## 循环的用法

### 1. for 循环

> for in 的用法

```py

for ele in '今天阳光真好':
    print(ele)
# 今
# 天
# 阳
# 光
# 真
# 好

# 注意: for i in 100: 会报错: int object is not iterable
# 跟 for 结合使用的 range
```

#### for 和 range

- range 的用法, 参数只能是整型的， 作用就是生成一个数字序列，用来遍历
- 允许指定开始和结束的参数，step: 用来指定步长, 支持负数, **(可正可负，决定迭代方向)**
- 可以搭配，break 和 continue 使用

range(stop)
range(start, stop)
range(start, stop, step)

```py
for i in range(5, 10):
    print(i)

for i in range(5, 10, 2):
    print(i) # 5 7 9

# 步长指定为: -2, 这个写法是错的，仅为：错误示范
# 迭代规则：当 step < 0 时，range() 会生成序列的前提是 start > stop（只有起始值大于结束值，才能按 “从大到小” 的方向生成有效元素）
for i in range(5, 10, -2):
    print(i) # 什么都不输出，但也不会报错

# 正确写法:
# 迭代规则：当 step < 0 时，range() 会生成序列的前提是 start > stop（只有起始值大于结束值，才能按 “从大到小” 的方向生成有效元素）
for i in range(10, 5, -2):
    print(i) # 10 8 6
```

```py
nums1 = [4,5,6]

for i in nums1:
    print("i===", i)
# 输出结果
# i=== 4
# i=== 5
# i=== 6
# range 的使用，索引常用于，需要用到索引值，进行各种判断的的场景
for i in range(len(nums1)):
#     print("i===", i)

# 输出结果
# i=== 0
# i=== 1
# i=== 2
```

### 2. while 循环

```py
i = 1
sum = 0

while i < 100:
    sum += i
    i += 1

print("sum=", sum)
```

### 3. break 和 continue

- break: 终止循环、控制死循环
- continue: 跳出本轮循环, **然后继续下一轮的循环**

#### 特别注意!!!

- 无论是 `break` 还是 `continue` 语句， 它们只能作用与： **一层循环体!!!**
- break 每次只跳出一次循环体。

### 3. for else 和 while else

**核心思想**: 当循环条件不再为真时，才会执行 else 语句。

- 如果使用了 `break`, 则会终止，类似于`return` 的用法

```py
nums1 = [6, 7, 8]
for i in nums1:
    print(i, "===")
else:
    print("for else 使用", "恭喜您，完成了哦")


# 使用 break 拦截else 分支里，打印的输出
# i = 0
# nums1_len = len(nums1)
# while True:
#     print(i, "===")
#     i += 1
#     if i == nums1_len:
#         break
# else:
#     print("while else 使用", "恭喜您，完成了哦")


# 不使用 break 拦截else 分支
j = 0
nums1_len = len(nums1)
while j <= nums1_len:
    print(j, "===")
    j += 1
else:
    print("while else 使用", "恭喜您，完成了哦")
```

**while else 可以很方便地检测循环的退出情况。**

### 4. 循环结构的嵌套

**打印一个九九乘法表**

```py
# while 循环实现 99乘法表

i = 1
while i <= 9:
    j = 1
    while j <= i:
        print(j, "*", i, "=", j * i, end=" ")
        j += 1
    print()
    i += 1


# for 循环实现 99乘法表
for i in range(1, 10):
    for j in range(1, i+1):
        print(j, "*", i, "=", i*j, end=" ")
    print() # 内层循环结束后的print()：用于换行

# 1 * 1 = 1
# 1 * 2 = 2 2 * 2 = 4
# 1 * 3 = 3 2 * 3 = 6 3 * 3 = 9
# 1 * 4 = 4 2 * 4 = 8 3 * 4 = 12 4 * 4 = 16
# 1 * 5 = 5 2 * 5 = 10 3 * 5 = 15 4 * 5 = 20 5 * 5 = 25
# 1 * 6 = 6 2 * 6 = 12 3 * 6 = 18 4 * 6 = 24 5 * 6 = 30 6 * 6 = 36
# 1 * 7 = 7 2 * 7 = 14 3 * 7 = 21 4 * 7 = 28 5 * 7 = 35 6 * 7 = 42 7 * 7 = 49
# 1 * 8 = 8 2 * 8 = 16 3 * 8 = 24 4 * 8 = 32 5 * 8 = 40 6 * 8 = 48 7 * 8 = 56 8 * 8 = 64
# 1 * 9 = 9 2 * 9 = 18 3 * 9 = 27 4 * 9 = 36 5 * 9 = 45 6 * 9 = 54 7 * 9 = 63 8 * 9 = 72 9 * 9 = 81
```

**for 循环，比 while 循环，简单，不用自己处理索引，也就是不用手动写`i += 1`**

**找出 10 以内的所有素数**

- 素数： 除了 1 和它自己，无法被其他整数整除的数

```py
for n in range(2, 10):
    # n: 2,3,4,5,6,7,8,9
    # 内层循环
    for x in range(2, n):
        if (n % x) == 0:
            break
    else: # 内层循环跑了一遍，没有能被其他整数整除的数
        print("是一个素数", n)

# 是一个素数 2
# 是一个素数 3
# 是一个素数 5
# 是一个素数 7
```

- range 中，start 和 end 相等，什么都不会输出

```py
n = 2
for x in range(2, n):
    print(x)
```

## List 的各种用法

- 几乎可以将所有类型的数据，都放进来

> List 的增删改查

### 1. append & extend & insert

> append 添加单个元素, 用 append 函数调用的形式，添加元素，更加直观

```py
nums1 = ['苹果','香蕉','薯片']

nums1.append('薯条')

# 使用切片语法
s = [1,2,3,4,5]
s[len(s):] = [6] # 等价于， s.append(6) 的用法

s[len(s):] = [7,8,9] # 7,8,9 也添加进去了
```

> extend 允许直接添加一个可迭代对象

**可迭代对象： 可被遍历的，如:list、dict 等**

> extend()方法的参数必须是一个可选代对象, 新的内容是追加到原列表最后一个元素的后面。

```py
nums1 = ['苹果','香蕉','薯片']
nums2 = ['薯条','可乐']

nums1.extend(nums2)
```

> insert, 在列表的任意位置，添加数据

- insert(start, val), 第 2 个参数，是指要插入的值

```py
s = [1,2,3,4,5]
s.insert(len(s), 6) # 末尾插入，等价于 append 的效果
```

### 2. List 的删除

> remove, 注意：如果列表中，存在多个匹配的元素，它只会删除第一个

```py
# remove, 每次移除一个元素， 作用： 将指定的元素删除
# 要注意：如果要移除的元素不存在，会报错
nums1 = ['苹果','香蕉','薯片']
nums1.remove('薯片')

nums1.remove('可乐') # 会报错

# 如果要删除，某个位置上的元素， pop(), 参数就是元素的下标值

nums1.pop(2) # 删除指定元素，并返回该元素


# 全部清空

nums1.clear()

# 待验证，直接将 nums1 = [], 置为一个 空的 list
```

#### 列表的诸多方法大合集

# Python 列表常用方法说明

| 方法                              | 含义                                                                                                                                                                                           |
| --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `s.append(x)`                     | 将 x 元素添加到 s 列表的末尾，相当于 `s[len(s):] = [x]`                                                                                                                                        |
| `s.extend(iterable)`              | 将可迭代对象中的每个元素依次添加到 s 列表的末尾，相当于 `s[len(s):] = iterable`                                                                                                                |
| `s.insert(i, x)`                  | 将 x 元素插入到 s 列表中的 i 位置（其它元素依次往后递推）。所以，`s.insert(0, x)` 是将 x 元素插入到 s 列表的开头；`s.insert(len(s), x)` 则是将 x 元素插入到 s 列表的末尾，等同于 `s.append(x)` |
| `s.remove(x)`                     | 删除 s 列表中第一个 x 元素；如果列表中不存在 x 元素，则抛出 `ValueError` 异常                                                                                                                  |
| `s.pop(i)`                        | 删除 s 列表中第 i 个元素，并将其返回；如果没有指定 i 参数，`s.pop()` 将删除最后一个元素并返回                                                                                                  |
| `s.clear()`                       | 删除 s 列表中的所有元素，相当于 `del a[:]`                                                                                                                                                     |
| `s.index(x[, start[, end]])`      | 返回 x 元素位于 s 列表的索引值（start 和 end 可选，指定开始和结束位置，不过返回的索引值仍然是以序列开始位置计算的）；如果找不到，则返回 `ValueError` 异常                                      |
| `s.count(x)`                      | 返回 x 元素在 s 列表中出现的次数                                                                                                                                                               |
| `s.sort(key=None, reverse=False)` | 对列表中的元素进行原地排序（key 参数指定一个用于比较的函数；reverse 参数用于指定排序结果是否反转）                                                                                             |
| `s.reverse()`                     | 原地反转列表中的元素（第一个与最后一个互换，第二个与倒数第二个互换，第三个与倒数第三个互换，...）                                                                                              |
| `s.copy()`                        | 返回 s 列表的一个浅拷贝，相当于 `s[:]`                                                                                                                                                         |

### 3. List 的修改

```py
nums1 = [7,8,9,10,11,12,16,18]

nums1[2] = 10

# 可结合切片语法使用

nums[:3] = [5,6,7]
```

### 4. List 的查询

```py
nums1 = [7,8,9]

nums1[0]
nums1[3]
nums1[-1]
nums1[0:3]
nums1[len(nums1) - 1]

# 使用切片语法
# 省略 start 和 end 查全部
nums[::]
```

### 5. List 的强大的切片语法

```py
nums = [1,2,3,4,5,6,7,8,9]

nums[0:]
nums[-1:]

# 省略 start 和 end 查全部
nums[::]

# start为0，省略end 查全部
nums[0:]

nums2 = [1,2,3,4,5,'今天天气真好']
# 设置步进的跨度值
print(nums2[0:6:2]) # [1, 3, 5]


# 同时省略 start 和 end, 步长设为2
print(nums2[::2]) # [1, 3, 5]

# 同时省略 start 和 end, 步长设为-2
print(nums2[::-2]) # ['今天天气真好', 4, 2]

# 同时省略 start 和 end, 步长设为-1, 查全部的值，只是顺序反过来
print(nums2[::-1])
```

**step, 设置为负数，代表的是迭代方向**

### 6. 多维列表 or 嵌套列表

```py
nums = [1,2,3,4,5,6,7,8,9]

nums[0:]
nums[-1:]
```

### 7. List 操作，特别注意是：浅拷贝，还是深拷贝

- 使用 copy() 或者 使用切片语法拷贝整个 list， 都属于 浅拷贝

### 8. List 的排序

```py
nums = [3,1,2,8,6,7]
nums.sort() # 先单独执行这个写法，再去打印: print
print(nums)


# 逆序
nums.reverse()

nums.sort(reverse=True) # 等价于: nums.reverse()



# 特别注意!!!
print(nums.sort()) # 错误写法， 错误写法， 会输出: None
```

### count(), 统计 list 里，有几个指定的元素， 求数量的

```py
s = [3,6,9,7,8,3,6,3]

print(s.count(3))
```

### 9. index()

- index() 会返回找到的第一个元素的下标值
- 有 2 个可选参数，index(x, start, end), 指定查找的开始和结束位置

```py
heros = ['蜘蛛侠','钢铁侠','其他','测试']

heros.index('钢铁侠') # 1

heros[heros.index('钢铁侠')] = '换一个值'
```

### 10. copy()

```py
nums = [3,5,6,6,6]

nums_copy = nums.copy() # 等价于：nums_copy = nums[:]
```

### 11. 列表的加法 & 乘法

> 列表也是允许，加法 和 乘法运算的

```py
list1 = [1,2,3]
list2 = [4,5,6]

print(list1 + list2)

# 乘法 *

list3 = [0] * 3
```

#### 乘法的使用上，有个点要特别注意！！！

```py
# 错误写法: 使用这种写法， 会导致，修改的时候，修改[0][1], 第一个元素时，会同步把[1][1], [2][1] 的元素，同步修改掉
list3_B = [[0] * 3] * 3

print(list3_B) # [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# 修改其中一个元素的值，来验证下

# 对 list3_B, 也同样的修改

list3_B[1][1] = 1 # [[0, 1, 0], [0, 1, 0], [0, 1, 0]] # 错误

# 明明只想修改一个元素， 却同步影响到了别的元素

# 解决办法，需要用到 is 运算符
# 使用is 比较2个值
A = [0] * 3

for i in range(3):
    A[i] = [0] * 3

A[1][1] = 1
print(A)

A[0] is A[1] # False

list3_B[0] is list3_B[1] # True
```

#### 引用类型，在内存空间中的引用形式

- A 里面 3 个元素，每个 list: 是对应 3 块空间
- list3_B 里面 3 个元素

![引用类型，在内存空间中的引用形式](/assets/images/python/list-cite.png)

```py
# 这种写法，内部嵌套的列表，不是3个独立的列表
# 是对同一个列表的3次引用而已
list3_B = [[0] * 3] * 3
```

### 12. 嵌套列表

1. 通过循环语句，来创建并初始化二维列表

```py
list3 = [0] * 3 # [0, 0, 0]

for i in range(3):
    list3[i] = [0] * 3
print(list3) # [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# 错误写法: 使用这种写法， 会导致，修改的时候，修改[0][1], 第一个元素时，会同步把[1][1], [2][1] 的元素，同步修改掉
list3_B = [[0] * 3] * 3

print(list3_B) # [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# 修改其中一个元素的值，来验证下

# 对通过遍历生成的list3, 进行修改操作
list3[1][1] = 1 [[0, 0, 0], [0, 1, 0], [0, 0, 0]] # 正确

# 对 list3_B, 也同样的修改

list3_B[1][1] = 1 # [[0, 1, 0], [0, 1, 0], [0, 1, 0]] # 错误
```

### 13. 嵌套列表 和 \*

```py
# 试图通过乘号对一个嵌套列表进行拷贝
# 但是它拷贝的只是对同一个列表的引用(只是拷贝了对其的引用)
B = [[0] * 3] * 3

print(B) # [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# 示例2, python 官方也给出了解释：它只是重复去引用它
lists = [[]] * 3
lists[0].append(3) # 修改其中一个元素，另外的元素也同步被修改了
print(lists) # [[3], [3], [3]]
```

### 14. is 运算符

> 用于检验 2 个变量，是否指向同一个对象的一个运算符

```py
x = '123'
y = '123'

print(x is y) # True, 因为指向同一个引用

x = [1, 2, 3]
y = [4, 5, 6] # 会开辟2块空间，指向不同的引用

x is y # False
```

> 列表是可变的，而字符串是不可变的

## print 结合 end 的用法

```py
print("666", end="") # end 里面没有空格
# 没有空格的效果，就挤在一起了：1 * 3 = 32 * 3 = 63 * 3 = 9， 应该是 2 * 3 = 6， 跟前一轮的1 * 3 = 3 挤在一起了
print("666", end=" ") # end 里面有空格

# 有空格的效果
i = 1
while i <= 9:
    j = 1
    while j <= i:
        print(j, "*", i, "=", j * i, end=" ") # 这里有空格
        j += 1
    print()
    i += 1

# 有空格的效果展示: 1 * 3 = 3 2 * 3 = 6 3 * 3 = 9

# 这2行中间的换行效果
# 6 * 6 = 36

# 1 * 7 = 7
```

### 1. Python 中的**序列切片语法**

> 截取列表（或序列）的最后 N 个元素

`history = history[-MAX_HISTORY:]` 的核心作用是**强制将 `history` 截断为最后 5 个元素**，确保其长度最多为 5，

- 常用于限制历史记录（如**对话**、操作日志、数据缓存）的长度。

#### 场景 1：history 长度 > 6（截断）

```python
MAX_HISTORY = 6
history = [1, 2, 3, 4, 5, 6, 7, 8]  # 长度为8
history = history[-MAX_HISTORY:]
print(history)  # 输出：[3, 4, 5, 6, 7, 8]（只保留最后6个）
```

#### 场景 2：history 长度 = 6（无变化）

```python
MAX_HISTORY = 6
history = [1, 2, 3, 4, 5, 6]  # 长度为6
history = history[-MAX_HISTORY:]
print(history)  # 输出：[1, 2, 3, 4, 5, 6]（原样保留）
```

#### 场景 3：history 长度 < 6（保留全部）

```python
MAX_HISTORY = 6
history = [1, 2, 3]  # 长度为3
history = history[-MAX_HISTORY:]
print(history)  # 输出：[1, 2, 3]（不足6个时，不截断，保留所有）
```

### 核心用途

这行代码是限制历史记录长度的“惯用写法”，比如：

- **聊天机器人的对话历史，只保留最近 5 轮**；
- 传感器数据缓存，只存最近 5 条采集值；
- 操作日志，只保留最近 5 次操作记录。

### 补充说明

- 若 `history` 是空序列（如 `[]`），执行后仍为空，不会报错；
- 该语法对字符串、元组等可切片对象同样生效（元组执行后仍为元组，列表仍为列表）。

### 核心用途

这行代码常用于“分组处理”场景，比如：

1. 对话历史分组：将连续的聊天记录按“一问一答（2 条为一组）”拆分；
2. 数据成对处理：传感器采集的成对数据（如温度+湿度）分组；
3. 批量处理：按固定数量（2 个）拆分列表，方便后续批量操作。

### 补充注意

- 切片 `history[i:i+2]` 不会报错：即使 `i+2` 超出列表长度，也只会取到最后一个元素；
- 步长和分组大小可灵活调整：比如把 `2` 改成 `3`，就是每 3 个元素为一组。

### 2. isinstance

`isinstance()` 是**判断一个对象是否属于指定类型（或多个类型之一）** 的内置函数，核心作用是做「类型检查」—— 确保变量的类型符合预期，避免因类型错误导致程序崩溃。

### 一、`isinstance()` 基本语法

```python
isinstance(对象, 类型/类型元组)

if isinstance(result, list):
```

- 返回值：**布尔值**（`True` 或 `False`）
  - 若「对象」是「指定类型」（或多个类型之一），返回 `True`；
  - 否则返回 `False`。

isinstance(result, list):`的作用就是「判断变量`result` 是否为列表类型」, 核心价值是类型校验—— 确保后续代码（如遍历、索引取值）能安全执行，避免因类型不匹配导致的程序错误，尤其适合处理 API 返回、文件读取等不确定类型的场景。

### 3. if name in PARSER_MAPPING

PARSER_MAPPING, 是一个字典

### 4. sys.argv[1]

```py
import sys

sys.argv
```

在 Python 中，`sys.argv` 是用于**获取命令行参数**的核心工具，相关属性的作用和使用场景如下，结合实例说明更易理解：

### 1. 先明确核心背景

当你在 **命令行（终端/CMD）** 中运行 Python 脚本时，除了脚本文件名本身，还可以在后面跟额外的“参数”，这些参数会被 Python 捕获并存储在 `sys.argv` 中，供脚本内部使用。

比如在命令行执行：

```bash
python test.py 张三 20 95.5
```

这里：

- `python` 是解释器命令
- `test.py` 是脚本文件名
- `张三`、`20`、`95.5` 是**额外传入的命令行参数**
  `sys.argv` 会把这些信息统一存储起来。

在命令行执行：

```bash
python test.py 张三 20 95.5
```

#### 输出结果：

```
sys.argv 完整列表： ['test.py', '张三', '20', '95.5']
脚本文件名： test.py
额外参数个数： 3
第一个额外参数（sys.argv[1]）： 张三
第二个额外参数（sys.argv[2]）： 20  转换为整数： 20
第三个额外参数（sys.argv[3]）： 95.5  转换为浮点数： 95.5
```

总结：`sys.argv` 是 Python 脚本与命令行交互的基础，核心作用是“接收外部传入的参数”，`sys.argv[1:]` （切片）可直接获取所有额外参数。

### requests 库的使用

```py
import requests

response = requests.get(
    "https://restapi.amap.com/v3/geocode/regeo",
    params={
        "key": AMAP_MAPS_API_KEY,
        "location": location
    }
)

# requests.post
response = requests.post(
    DOUBAO_URL,
    headers=headers,
    json=body,
    timeout=TIMEOUT
)
```

### str.endswith('.py')

```py
is_python = server_script_path.endswith('.py')
```

### import_module

> import_module 的核心作用是 **动态导入模块——** 即运行时根据字符串指定的模块路径，动态加载对应的 Python 模块，返回模块对象。

```py
from importlib import import_module

x = import_module('models.' + model_name)

# 动态导入的典型用法，目的是根据 model_name 变量，加载 models 包下对应的子模块，并使用该模块中的 Config 类：
config = x.Config(dataset)

# eg: model_name = bert， 则读取的是：models/bert.py 文件，这个文件里，定义了 class Config(object):
```

### Flask 框架

```py
from flask import Flask, jsonify, make_response
from flask_socketio import SocketIO, emit

socketio = SocketIO(cors_allowed_origins='*', async_mode='threading')
app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False
socketio.init_app(app)
```

**基于 Flask 框架搭建 Web 应用+WebSocket 实时通信服务** 的核心初始化代码，主要作用是创建 Flask 应用实例、配置基础参数，并初始化支持跨域的 WebSocket 服务，让应用既能处理普通 HTTP 请求，又能实现客户端与服务器的实时双向通信。

### 1. 导入依赖库

```python
from flask import Flask, jsonify, make_response
from flask_socketio import SocketIO, emit
```

- `Flask`：创建 Web 应用的核心类（Flask 框架的入口）；
- `jsonify`：快速将 Python 字典/数据转换成 JSON 格式的 HTTP 响应（方便接口返回 JSON 数据）；
- `make_response`：自定义 HTTP 响应（比如设置响应头、状态码等）；
- `SocketIO`：Flask 生态中支持 WebSocket 协议的扩展（负责实时通信）；
- `emit`：WebSocket 中用于**发送消息**的函数（服务器向客户端发消息，或客户端向服务器发消息）。

### 2. 初始化 WebSocket 实例

```python
socketio = SocketIO(cors_allowed_origins='*', async_mode='threading')
```

创建 WebSocket 服务实例，并配置两个关键参数：

- `cors_allowed_origins='*'`：允许所有域名的客户端跨域连接（比如你的前端页面部署在 `http://localhost:8080`，后端 Flask 部署在 `http://localhost:5000`，跨域请求不会被浏览器拦截，开发阶段常用 `*` 简化配置，生产环境建议指定具体域名）；
- `async_mode='threading'`：指定 WebSocket 的异步模式为“线程模式”（Flask 原生是同步框架，通过线程处理并发的 WebSocket 连接，保证实时通信不阻塞其他请求，适合中小型应用）。

### 3. 初始化 Flask 应用实例

```python
app = Flask(__name__)
```

- `Flask(__name__)`：创建 Flask 应用核心对象 `app`；
- `__name__` 是 Python 的内置变量，代表当前模块名，Flask 会通过它定位应用的根目录（比如查找静态文件、模板文件的路径）。

### 4. 配置 Flask 应用参数

```python
app.config["JSON_AS_ASCII"] = False
```

- 关闭 JSON 响应的 ASCII 编码限制（默认情况下，`jsonify` 会把中文等非 ASCII 字符转换成 `\uXXXX` 格式，设置为 `False` 后，会直接返回中文原文，方便前端显示）。

### 5. 关联 WebSocket 与 Flask 应用

```python
socketio.init_app(app)
```

- 将之前创建的 WebSocket 实例 `socketio` 与 Flask 应用 `app` 绑定，让 Flask 应用同时支持：
  1. 普通 HTTP 接口（比如 `@app.route('/api/data')` 定义的接口）；
  2. WebSocket 实时通信（比如客户端通过 `ws://xxx` 连接服务器，实现消息推送、实时聊天等）。

### 这段代码的典型使用场景

有了这些初始化后，你可以：

1. 写普通 HTTP 接口（比如查询数据）：
   ```python
   @app.route('/api/get_user', methods=['GET'])
   def get_user():
       return jsonify({"name": "张三", "age": 20})  # 中文正常显示
   ```
2. 写 WebSocket 实时通信逻辑（比如服务器向客户端推送消息、客户端之间聊天）：

   ```python
   # 客户端连接 WebSocket 时触发
   @socketio.on('connect')
   def handle_connect():
       print("有客户端连接成功！")
       emit('welcome', '欢迎加入实时通信！')  # 向连接的客户端发消息

   # 接收客户端发送的"chat_message"类型消息
   @socketio.on('chat_message')
   def handle_chat_message(msg):
       print(f"收到消息：{msg}")
       socketio.emit('broadcast_message', msg)  # 向所有连接的客户端广播消息
   ```

### 总结

这段代码是一个 **支持跨域、支持 JSON 中文显示、同时具备 HTTP 接口和 WebSocket 实时通信能力** 的 Flask 应用基础骨架。

后续只需：

- 用 `@app.route` 定义 HTTP 接口；
- 用 `@socketio.on` 定义 WebSocket 消息处理逻辑；
- 运行 `socketio.run(app, debug=True)` 启动服务，即可实现普通接口调用和实时消息交互（比如聊天、实时数据推送等场景）。

### usage

```py
@app.route("/health", methods=["GET"])
def check():
    response = make_response(
        jsonify(health="healthy"),
        200,
        {'content-type': 'application/json'}
    )
    return response
```

```py
@socketio.on('connect')
def connected_msg():
    manager = socketio.server.manager
    connections_count = len(manager.rooms['/']) - 1
    logger.info(f'当前连接数: {connections_count}')
    logger.info('client connected.')
```

#### 启动服务：socketio.run(app, debug=True)

```py
if __name__ == "__main__":
    socketio.run(
        app,
        allow_unsafe_werkzeug=True,
        host='0.0.0.0',
        port=os.getenv("FLASK_SERVER_PORT", 8080)
    )
```

## traceback.print_exc()

> 用 `traceback.print_exc()` 会输出 完整的错误追踪栈

```py
import traceback

try:
    10 / 0
except Exception as e:
    print("出错了：")
    traceback.print_exc()  # 打印完整错误信息
```

### 输出结果

```text
出错了：
Traceback (most recent call last):
  File "test.py", line 4, in <module>
    10 / 0
ZeroDivisionError: division by zero
```

### python 知识点组合使用

```py
# 仅展示伪代码
# 示例一:
# if 嵌套 for 循环， if and 使用
if contents:
    for content in contents:
        if content.role == 'user' and content.parts:
            if content.parts[0].text:
                last_msg_text = content.parts[0].text
                break # Found the last msg text


# 示例二:
if not 变量名

if str not in 变量名

if not name and 变量名

if name:

# if 变量名 in 一个字典：
# 这里的 mock_weather_db， 是一个字典
if city_normalized in mock_weather_db:
```

### 将变量置为 null

```py
# 先置为None, 再去赋值
greeting_agent = None

greeting_agent = Agent()
```

### f"" 语法糖使用

```py
# f""表达式，除了使用{}, 结合if 使用
print(f"Google API Key set: {'Yes' if 变量名 and 变量名1 != '66' else 'No (REPLACE PLACEHOLDER!)'}")
```

### try except 使用

- 错误处理
- 异常处理

### hasattr 使用

```py
# 判断对象里是否有某个属性
if hasattr(module, "root_agent"):
        return module.root_agent
    else:
        raise Error("No root_agent found")
```

### async for 的含义

`async for` 的含义:

- `async for` 表示在异步上下文中逐个获取事件（event），每次等待下一个事件就绪（例如从网络、队列、流等异步源中获取）。

```py
async def process_events(ctx):
    async for event in self.some_sub_agent.run_async(ctx):
        yield event
```

`async def` 的含义:

1. 在 `async def` 函数中使用 `yield`，会让这个函数变成一个 `异步生成器函数`（asynchronous generator function）。

- 在 async def 函数中使用 yield，会让这个函数变成一个 异步生成器函数（asynchronous generator function）。
- **调用该函数不会立即执行函数体**，而是返回一个 异步生成器对象（asynchronous generator）。
- **外部可以通过 async for 来消费这个生成器产生的值（即 event）**。

### 条件性或迭代式工作流程

```py
if/elif/else
for/while 循环
try/except
```

### `super().__init__()` 使用

- 直接写`super().__init__()`, 它自己就会去遍历，继承了哪些父类

```py
# 伪代码
class MultiHeadSelfAttention(nn.Module):
    def __init__(self, embed_size, num_heads):
        super().__init__()

```

### print()函数，end 的秒用

```py
print("getItem", end=' -> ')

# getItem -> getItem -> getItem -> True
```

### 装饰器@override

```py
# 需要引入的包
# Python 本身没有内置 @override 装饰器，这个装饰器通常来自第三方库（如 typing_extensions）或自定义实现，
# 核心作用是：1. 显式声明 “该方法重写了父类的同名方法”，让代码意图更清晰；
# 核心作用是：2. 静态检查工具（如 IDE、mypy）能通过这个装饰器检测错误（比如父类没有该方法却标注了 @override）。

# 日常开发中，建议在子类重写父类方法时添加该装饰器，让代码更易读、易维护。
from typing_extensions import override

# 定义父类
class Parent:
    def say_hello(self):
        print("Hello from Parent")

# 定义子类，重写父类方法
class Child(Parent):
    # 用 @override 标记该方法重写了父类的 say_hello
    @override
    def say_hello(self):
        print("Hello from Child")

# 测试
if __name__ == "__main__":
    child = Child()
    child.say_hello()  # 输出：Hello from Child
```

### `super().__init__()` 的使用场景

- 当某个类，继承了一个父类的时候，直接调用父类的 `__init__()` 处理一些问题，直接丢给父类去解决

```py
# 这个语句核心作用是: 在子类的构造方法中调用父类的构造方法，确保父类的初始化逻辑能被正确执行。
# 1. 最常见的场景是子类既有自己的初始化逻辑，又需要复用父类的属性初始化：

class Parent:
    def __init__(self, name):
        # 父类初始化name属性
        self.name = name
        print(f"父类初始化：name = {self.name}")

class Child(Parent):
    def __init__(self, name, age):
        # 第一步：调用父类的__init__，初始化父类的name属性
        # 尽量先初始化：父类属性
        super().__init__(name) # 若注释掉这一行，则会报错：AttributeError: 'Child' object has no attribute 'name'
        # 第二步：子类自己的初始化逻辑，添加age属性
        self.age = age
        print(f"子类初始化：age = {self.age}")

# 测试
child = Child("小明", 18)
# 输出：
# 父类初始化：name = 小明
# 子类初始化：age = 18
print(child.name)  # 能正常访问父类初始化的name，输出：小明
print(child.age)   # 输出：18
```

- 2. 多继承场景：按 MRO 顺序调用父类构造方法

```py
Python 支持多继承，super() 会按照类的 MRO（方法解析顺序） 依次调用父类的 __init__，避免手动调用多个父类构造方法的繁琐：

class Father:
    def __init__(self, height):
        self.height = height
        print(f"Father初始化：height = {self.height}")

class Mother:
    def __init__(self, weight):
        self.weight = weight
        print(f"Mother初始化：weight = {self.weight}")

# 多继承子类
class Child(Father, Mother):
    def __init__(self, height, weight, score):
        # 按 MRO 顺序调用 Father → Mother 的 __init__
        super().__init__(height)  # 调用 Father 的 __init__
        # 注意：多继承时，需手动调用第二个父类的 __init__（super 只按 MRO 走）
        Mother.__init__(self, weight)
        self.score = score

# 测试
child = Child(180, 60, 95)
# 输出：
# Father初始化：height = 180
# Mother初始化：weight = 60
print(child.height, child.weight, child.score)  # 180 60 95
```

### MRO 顺序

- super 只按 MRO 走

### 事件循环 + 异步

- 使用`asyncio.run()`或管理事件循环。

### assert 用法

```py
# Create parent agent and assign children via sub_agents
coordinator = LlmAgent(
    name="Coordinator",
    model="gemini-2.0-flash",
    description="I coordinate greetings and tasks.",
    sub_agents=[ # Assign sub_agents here
        greeter,
        task_doer
    ]
)


# Framework automatically sets:
# assert greeter.parent_agent == coordinator
# assert task_doer.parent_agent == coordinator
```

### next 用法

#### 代码拆解

```python
tool_block = next(
    block for block in resp.content if block.type == "tool_use"
)
```

- 内层的 `block for block in resp.content if block.type == "tool_use"` 是一个**生成器表达式**（可迭代对象），作用是遍历 `resp.content` 中的每个 `block`，筛选出 `type` 等于 `"tool_use"` 的 block；
- `next()` 作用于这个生成器表达式，会**取出第一个满足条件的 block**，并赋值给 `tool_block`；
- 如果 `resp.content` 中没有任何 `block` 的 `type` 是 `"tool_use"`，这行代码会直接抛出 `StopIteration` 异常（这是最需要注意的点）。

#### 简化示例

- 用简单的列表模拟 `resp.content`，帮你直观理解：

```python
# 模拟 resp.content：包含多个block对象（用字典模拟）
resp_content = [
    {"type": "text", "content": "你好"},
    {"type": "tool_use", "content": "调用工具A"},  # 第一个匹配的block
    {"type": "tool_use", "content": "调用工具B"}
]

# 你的代码逻辑（简化版）
tool_block = next(block for block in resp_content if block["type"] == "tool_use")
print(tool_block)  # 输出：{'type': 'tool_use', 'content': '调用工具A'}
```

#### 4. 更安全的写法（推荐）

- 为了避免异常，建议使用 `next()` 的第二个参数（默认值），比如匹配不到时返回 `None`：

```python
# 安全写法：匹配不到返回 None
tool_block = next(
    (block for block in resp_content if block["type"] == "tool_use"),
    None  # 默认值：无匹配元素时返回 None
)

if tool_block is not None:
    print("找到tool_use块：", tool_block)
else:
    print("未找到tool_use块")
```

#### `next()` 的其他基础用法

- 除了结合生成器表达式，`next()` 也常用于手动遍历迭代器：

```python
# 创建一个迭代器
nums = iter([1, 2, 3])

# 逐个取出元素
print(next(nums))  # 1
print(next(nums))  # 2
print(next(nums))  # 3
print(next(nums, "结束"))  # 迭代器已空，返回默认值"结束"（而非抛异常）
```

#### 总结

1. `next(iterable)` 核心是**从可迭代对象中取第一个/下一个元素**，无元素时抛 `StopIteration`；
2. `next(iterable, default)` 是更安全的写法，无元素时返回 `default`（如 `None`）；

- 回顾了下，列表推导式的用法

### python 中，类型的使用

```py
def __init__(self):
    # 核心记忆存储：保存所有对话历史（用户+助手+工具调用/结果）
    self.chat_memory: List[Dict[str, Any]] = []

def get_full_memory(self) -> List[Dict[str, Any]]:
    """获取完整的对话记忆"""
    return self.chat_memory
```

### @staticmethod 的使用

- 这个静态方法就是让你做到，在类里边去定义一个不需要绑定的函数，
- 创建一个静态方法，使用的装饰器是 `@staticmethod`

### 核心语法进阶

1. 装饰器（Decorator）
2. 生成器（Generator）
3. 异步编程（async/await）

### 语法收集、后面需要再次整理的部分

```py
# 这行代码是 Python 中连续比较结合逻辑非的典型用法
if not 0.0 <= v <= 1.0:

# name := ...：海象运算符，作用是先赋值（把 skill.get("name") 的结果赋值给变量 name），再判断；
# if ...：判断赋值后的 name 是否为 “真值”（非空、非 0、非 None 等）。
if name := skill.get("name"):
```

#### 示例演示

```py
# 测试用的skill字典列表
skills = [
    {"name": "Python编程", "level": 90},
    {"name": "", "level": 50},  # name为空字符串（假值）
    {"level": 70},  # 无name键（get返回None）
    {"name": "SQL查询", "level": 85}
]

# 遍历并筛选有效技能名
for skill in skills:
    # 海象运算符：赋值+判断一步到位
    if name := skill.get("name"):
        print(f"有效技能：{name}")
    else:
        print("无效技能（无名称或名称为空）")
```

### md 文件中，这是什么格式

```yaml
# 仅支持纯文本输入
defaultInputModes:
  - 'text/plain'
```

### 深浅拷贝的概念

```py
# 选定后，加载核心逻辑（初始化）
skill = all_skills_in_memory[skill_name].copy() # 复制基础信息，避免修改原数据
```

### 怎么用 python 封装一个 Service

```py
from typing import Any, Optional, List, Dict
import logging

class UserService:
    """用户服务示例"""

    def __init__(self, db_connection=None, config: Dict = None):
        self.db_connection = db_connection
        self.config = config or {}
        self.logger = logging.getLogger(self.__class__.__name__)

    def get_user(self, user_id: int) -> Optional[Dict]:
        """获取用户信息"""
        try:
            # 业务逻辑
            user = self._fetch_user_from_db(user_id)
            if not user:
                self.logger.warning(f"用户 {user_id} 不存在")
                return None

            # 数据处理
            user = self._process_user_data(user)
            return user

        except Exception as e:
            self.logger.error(f"获取用户失败: {e}")
            raise

    def create_user(self, user_data: Dict) -> Dict:
        """创建用户"""
        # 数据验证
        self._validate_user_data(user_data)

        # 业务逻辑
        user = self._save_user_to_db(user_data)

        # 后续处理
        self._send_welcome_email(user)

        return user

    def _fetch_user_from_db(self, user_id: int) -> Optional[Dict]:
        """私有方法：从数据库获取用户"""
        # 模拟数据库操作
        pass

    def _validate_user_data(self, user_data: Dict) -> None:
        """数据验证"""
        required_fields = ['username', 'email']
        for field in required_fields:
            if field not in user_data:
                raise ValueError(f"缺少必要字段: {field}")
```

### .2f, 也就是保留 2 位小数

```py
(置信度={confidence:.2f})
```

`.2f` 是 Python **字符串格式化（浮点数字格式化）** 中的专用格式说明符，核心作用是：将一个数字（整数或浮点数）格式化为 **保留 2 位小数的浮点数形式**。

### 二、逐部分拆解 `.2f`

我们可以把 `.2f` 拆成 3 个关键部分，更易理解：

1.  **`f` 的含义**：
    `f` 是 `float`（浮点数）的缩写，它指定了格式化的类型——将目标数字以「十进制浮点数」的形式展示（区别于整数 `d`、字符串 `s`、科学计数法 `e` 等格式）。
    无论原始数字是整数（如 `5`）还是浮点数（如 `3.14159`），使用 `f` 格式化后，都会呈现为浮点数格式。

2.  **`.2` 的含义**：
    `.` 后面的数字 `2` 表示 **指定保留的小数位数为 2 位**。
    若将 `2` 改为其他数字（如 `.1f` 保留 1 位、`.3f` 保留 3 位），则会对应保留相应位数的小数；若省略 `.2` 直接写 `f`，默认会保留 6 位小数。

3.  **补充：自动四舍五入特性**
    当原始数字的小数位数超过指定的 2 位时，格式化会自动进行 **四舍五入** 处理，而非直接截断多余的小数位。

### 变量前面加\_

**\_单个下横线开头的变量**，一般来说，单个下横线开头的变量，是：**仅供内部使用的变量**，属于约定俗成的命名规则，所以当看到这样的名字我们**就不要随意的去访问它，更不要试图去修改它**。

### python 中的类型使用

```py
def get_statistics(self) -> dict:
    """获取统计信息"""
    return {
        "count": 9
    }
```

### 解包操作

```py
for row in results:
    id, name, description = row
```

### if 判断是否存在

```py
# 语法: if variable is not None (语义化写法)  val if True else otherval
# if 后的条件成立，则取 val, 反之，则取：otherval
# category: category if category is not None else "test_category"

"metadata": {
    "version": version,
    "category": category if category is not None else "test_category"
}
```

### 代码中常写

```py
formatted_results = []
for row in results:
    id, agent_uid, name, description, tags, version, isPublic = row
    # 解析 tags（假设存储为逗号分隔的字符串）
    # tags_list = tags.split(",") if tags else []

    formatted_results.append({})
```

### 函数嵌套函数使用

### import yaml

```py
# !pip install pyyaml

# 1. 读取 YAML 文件
import yaml

# 从文件读取
with open('config.yaml', 'r', encoding='utf-8') as f:
    data = yaml.safe_load(f)  # 推荐使用 safe_load
    print(data)

# 从字符串读取
yaml_str = """
name: John
age: 30
skills:
  - Python
  - JavaScript
"""
data = yaml.safe_load(yaml_str)
print(data)

# 2. 写入 YAML 文件
import yaml

data = {
    'name': 'Alice',
    'age': 25,
    'skills': ['Python', 'Django', 'Docker'],
    'address': {
        'city': 'Beijing',
        'zipcode': '100000'
    }
}

# 写入文件
with open('output.yaml', 'w', encoding='utf-8') as f:
    yaml.dump(data, f, default_flow_style=False, allow_unicode=True)

# 转换为字符串
yaml_string = yaml.dump(data, default_flow_style=False, allow_unicode=True)
print(yaml_string)


# 安全加载
import yaml

# 安全的加载方式，防止执行任意代码
yaml.safe_load(yaml_content)

# 配置文件管理
# config.yaml
database:
  host: localhost
  port: 5432
  username: admin
  password: secret
  database: mydb

server:
  host: 0.0.0.0
  port: 8000
  debug: true

plugins:
  - redis
  - celery
  - cache
```

### sys.argv 使用

```py
# 常用于，执行某个py 文件时，指定的参数
# python demo.py <技能名> --path <输出目录>

# 获取参数
def main():
    if len(sys.argv) < 4 or sys.argv[2] != '--path':
        # 此处省略代码
    skill_name = sys.argv[1]
    path = sys.argv[3]
```

### hasattr

- 判断对象里是否有某个属性

```py
file_id = None
# for 循环，嵌套 if, 嵌套 for 循环，内层循环里：if hasattr 使用，结合break 使用
for block in response.content:
    if block.type == 'tool_use' and block.name == 'code_execution':
        # File ID is in the tool result
        for result_block in block.content:
            if hasattr(result_block, 'file_id'):
                file_id = result_block.file_id
                break
```

### `from [模块名称] import {对象名称}`

```py
from [模块名称] import { module1, module2 }
```

### 集合的用法

```py
expanded_tokens = set()
expanded_tokens.add("hm")

print(expanded_tokens)  # hm

# expanded_tokens.add([4, 5, 6]) # 不能add 一个列表，报错：TypeError: unhashable type: 'list'

expanded_tokens.add((6, 8, 9))  # 但是可以add 一个 元组
print(expanded_tokens)  # {(6, 8, 9), 'hm'}

# 使用 in
s = set("Hmyjjy")
print("H" in s) # True

# remove, 移除某个元素
s = {1, 2, 3, 4, 5}
# 删除存在的元素
s.remove(3)
print(s)  # {1,2,4,5}

# 删除不存在的元素（报错）
# s.remove(6)  # KeyError: 6
```

1. `set`对象不可下标, 因为：**集合是无序的，所以不能通过下标索引的形式去获取**。
2. 不能 add 一个列表，但是可以 add 一个元组
3. 利用这个**唯一性**的特性，我们可以很方便的实现去重的操作
4. 集合推导式
5. `pop()`, 用于随机从集合中弹出一个元素

- 方法对比与使用建议

| 方法        | 元素不存在时    | 是否指定元素 | 适用场景                   |
| ----------- | --------------- | ------------ | -------------------------- |
| `remove()`  | 报错            | 是           | 确定元素存在，需严格校验   |
| `discard()` | 不报错          | 是           | 不确定元素是否存在（推荐） |
| `pop()`     | -（空集合报错） | 否（随机）   | 无需指定元素，只需删除一个 |

### 字典推导式

```py
d = {"name": "hmyjy", "age": 18, "sex": 1}

list_1 = [(key + "666", value) for key, value in d.items()]

print(list_1)  # [('name666', 'hmyjy'), ('age666', 18), ('sex666', 1)]
```

### for 循环中，continue 的使用

```py
for s in list1:
    if 某种情况下
        continue
    if 某种情况下
        continue
    # 上面两种情况下，跳出本次循环
    # 继续执行下面的逻辑
    if True:
        temp = xx
return {}
```

- 还有，for 循环中，break 的使用

### 2 个 list 进行拼接

```py
tokens1 + tokens2
```

### 切片语法

```py
list_1 = [5,6,7,8,9]
print(list_1[:3]) # [5, 6, 7]
```

### Python 的类型注解（Type Hint）

```py
from typing import Any  # Any仍需导入

# 类型注解：key是str，value是任意类型
data: dict[str, Any] = {
    "name": "Python编程",  # value是str
    "level": 90,          # value是int
    "tags": ["基础", "进阶"],  # value是list
    "is_valid": True,     # value是bool
    "metadata": None      # value是None
}

# 验证：所有key都是字符串，value类型不限
print(data["name"])  # 正常访问
data["score"] = 85.5  # 新增float类型的value，符合注解要求
```

### range

```py
for i in range(0, 10):

for in in range(0, n-1, -1):
```

### from 引入包

```py
from ..目录名称.文件名称 # 上一级

from .文件名称 # 同级
```

### 切片语法

```py
list_1 = [1,2,3,4,5,6,7,8,9,10,11,12]

# 左开右闭
print(f"从后面截取: {list_1[-5:]}")  # 从后面截取: [8, 9, 10, 11, 12]

print(f"从后面截取: {list_1[-3:]}")  # [10, 11, 12]
```

### print() 函数中，flush=True 的作用

Python 的 `print()` 函数默认会把输出内容先存入**缓冲区**，而不是直接打印到终端/控制台。只有当缓冲区满了、程序结束，或者遇到换行符 `\n` 时，才会把缓冲区的内容一次性输出。

设置 `flush=True` 的作用就是**强制刷新缓冲区**，忽略上述默认规则，让 `print()` 的内容立刻、直接输出到终端，而不等待缓冲区触发刷新条件。

#### 示例 1：默认情况（flush=False）

```python
import time

# 默认 flush=False，内容会先存缓冲区
print("正在加载...", end="")  # end="" 取消默认换行符
time.sleep(3)  # 暂停3秒
print("完成")
```

**运行效果**：程序会先暂停 3 秒，然后一次性输出 `正在加载...完成`，中间不会看到任何内容。

#### 示例 2：设置 flush=True

```python
import time

# 设置 flush=True，强制立即输出
print("正在加载...", end="", flush=True)
time.sleep(3)  # 暂停3秒
print("完成")
```

**运行效果**：程序运行后会立刻显示 `正在加载...`，等待 3 秒后再追加显示 `完成`，实现了实时输出。

#### 常见使用场景

1. **实时进度提示**：比如打印进度条、加载状态（如 `下载中：50%`），需要即时更新显示，而不是等程序结束才一次性输出。
2. **长时间运行的程序**：比如爬虫、数据分析程序，需要实时打印运行日志（如 `已处理第100条数据`），方便监控程序状态。
3. **调试程序**：排查长时间运行的代码时，即时输出中间结果，能快速定位问题，而不是等程序结束才看到所有日志。

#### 总结

1. `flush=True` 会强制跳过 Python 的输出缓冲区，让 `print()` 的内容**立即显示**在终端，而非等待缓冲区触发刷新。
2. 核心使用场景：需要实时输出的进度提示、日志监控、调试等场景。


### try except

```py
try:
    print(666)
except Exception as e:
    print(f"API调用异常: {str(e)}")
```

### enumrate

```py
list_1 = [4,5,6]
for i, page in enumerate(list_1):
    print(i, page)
    # 0 4
    # 1 5
    # 2 6
```

### 地板除

- 整数的地板除`//`永远是整数

```py
10 // 3 # 3
```

### Python 类中 `__call__` 方法的作用

```py
class Test:
    def __init__(self):
        self.name = "测试"

    # 定义 __call__ 方法
    def __call__(self):
        print(f"我是{self.name}，我可以像函数一样被调用！")

obj = Test()
obj()  # ✅ 正常运行：我是测试，我可以像函数一样被调用！
```

1. **`__call__` 让对象可以像函数一样 `obj()` 调用**。

### from collections import Counter

```py
# 统计列表元素次数

from collections import Counter

# 统计列表中每个数字出现几次
nums = [1, 2, 2, 3, 3, 3, 4]
count = Counter(nums)

print(count)
# 输出：Counter({3: 3, 2: 2, 1: 1, 4: 1})
```

### 元组的使用

```py
questions = [
    ("利率上升，影响房地产市场。", "高利率对房地产有一定的冲击。"),
    ("油价大幅度下跌，能源公司面临挑战。", "未来智能城市的建设趋势越加明显。"),
    ("股票市场今日大涨，投资者乐观。", "持续上涨的市场让投资者感到满意。")
]

for q in questions:
    print(f"句子1:{q[0]}, 句子2:{q[1]}")

"""
句子1:利率上升，影响房地产市场。, 句子2:高利率对房地产有一定的冲击。
句子1:油价大幅度下跌，能源公司面临挑战。, 句子2:未来智能城市的建设趋势越加明显。
句子1:股票市场今日大涨，投资者乐观。, 句子2:持续上涨的市场让投资者感到满意。
"""
```

## `yield` 使用

`yield` 是 Python 中**生成器（Generator）的核心关键字**，它的本质是把函数变成一个 “懒加载” 的迭代器——用到数据时才生成，**不用不占内存**，这是它最核心的价值。


### 生成器函数（yield）

```py
def generator_func():
    for i in range(3):
        yield i  # 每次返回一个值，函数暂停

# 调用函数得到的是生成器对象，不是数据
g = generator_func()
print(g)  # 输出：<generator object generator_func at 0x...>

# 手动取值：next() 或 for 循环
print(next(g))  # 0
print(next(g))  # 1
print(next(g))  # 2
# 再调用会报错：StopIteration
```

## 26-05-11

### 日常 study

- @classmethod
- @staticmethod

## 26-09-14

### `os 的用法`

```Text
os.path.isdir
os.listdir
os.path.join
os.path.isfile
```

这三个函数是 Python `os` 模块中进行**文件和目录**操作最基础、最常用的组合。

```py
print(os.path.isdir("/usr/local"))      # True (如果是目录)

# 列出指定目录下的所有条目（文件和子目录名）。
# 返回值：字符串列表 list[str]
os.listdir(path=".")

# 智能拼接一个或多个路径组件，自动处理操作系统的路径分隔符。
os.path.join(path, *paths)

# ✅ 正确用法
os.path.join("/home/user", "docs", "file.txt")
# Linux/Mac: '/home/user/docs/file.txt'
# Windows:   '\\home\\user\\docs\\file.txt'

# ⚠️ 绝对路径会截断前面的部分
os.path.join("/home/user", "/etc", "config")
# 结果: '/etc/config'  （"/home/user" 被丢弃了）

# ❌ 永远不要手动拼接
"/home/user" + "/" + "docs"  # 跨平台时会出错
```


| os 写法 | pathlib 等价写法 |
| :--- | :--- |
| `os.path.isdir(p)` | `Path(p).is_dir()` |
| `os.listdir(p)` | `list(Path(p).iterdir())` |
| `os.path.join(a, b)` | `Path(a) / b` |
| `os.path.isfile()` | `Path(a).is_file()` |


```py
from pathlib import Path

skill_dir = "skills"

Path(skill_dir).is_dir()

for skill_dir in Path(skill_dir).iterdir():

    skill_md_path = skill_dir / "SKILL.md"

    parse_skill_md(skill_md_path)
```


## 26-09-16

`yield`、`Generator`

## 26-09-19

```py
import hashlib

hashlib.md5()

# 建议用这个
hashlib.sha256()

def _hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


import threading

_cache_lock = threading.Lock()

with _cache_lock:


import logging

logger = logging.getLogger(__name__)


from pydantic import BaseModel, Field

class ModelConfig(BaseModel):
    name: str

# 创建实例
parameters = ModelConfig(name="test")

print(parameters.model_dump())
# 输出: {'name': 'test'}
```


```Text
@classmethod
@staticmethod

get

for e in eList:

if name in nameLists:

## get
props_raw = raw.get("properties", {})
required = raw.get("required", [])
```


## 26-10-06

- 字典解包

**总结：** `**` 的作用是把字典变成 `关键字参数`（`key=value` 的形式），**接收方必须支持这些关键字参数**，否则就会报 `invalid keyword argument` 错误。

1. **`data` 是什么？**
   `yaml.safe_load(f)` 会读取 YAML 文件，并将其解析为一个 Python **字典（dict）**。
   假设你的 YAML 文件内容如下：
   ```yaml
   host: "127.0.0.1"
   port: 8080
   debug: true
   ```
   那么 `data` 变量的值就是一个字典：
   ```python
   data = {'host': '127.0.0.1', 'port': 8080, 'debug': True}
   ```

```py
def show(name:str, age:int):
    print(f"name: {name}, age:{age}")

category = {
    "name": "hm",
    "age": 18
}

print(show(**category)) # name: hm, age:18
```

## 26-10-08

### 迭代器和生成器

- 列表: [1,2,3]
- 元组: (0,1,2)
- 字典: {0:0, 1:1}
- 集合: set([0,1,2])

> 可迭代(iterable)

- 迭代器(`iterator`) 提供了一个`next` 方法
    - 调用这个方法，要么得到下一个对象
    - 要么得到一个 `StopIteration`的错误


- 字典是采用哈希表实现
- `next` 函数可以不重复不遗漏地一个一个拿到所有元素

> 可迭代对象通过 `iter()` 函数返回一个迭代器，再通过`next()`函数就可以实现遍历


> 生成器是懒人版本的迭代器


1. 声明一个迭代器很简单，`[i for i in range(1000)]`
2. 但是一开始我们并不知道，我们需要多少，因此`生成器`的概念应运而生

### 生成器写法, 小括号括起来

```py
(i for i in range(1000))
```

