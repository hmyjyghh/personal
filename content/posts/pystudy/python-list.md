## 强大的python 语法

### 使用切片语法

```py
# 使用切片语法
s = [1,2,3,4,5]
s[len(s):] = [6] # 等价于， s.append(6) 的用法

s[len(s):] = [7,8,9] # 7,8,9 也添加进去了

print(s)
```

### 用切片修改 list

```py
heros = ['蜘蛛侠','钢铁侠','其他','测试']

heros[3:] = ['今天', '明天', '下周一']
# ['蜘蛛侠', '钢铁侠', '其他', '今天', '明天', '下周一']
```


### 使用切片语法拷贝整个list
```py
nums_copy = nums[:] # 没有指定start， 也没有指定 end
```


### 使用切片语法，完成 del 功能

```py
x = [1,2,3,4,5,6]
del x[1:4]

y = [1,2,3,4,5,6]
y[1:4] = [] # 这个写法，跟del x[1:4] 效果一样

# 示例二，清空一个list
y= [1, 2, 3, 4, 5]
del y[:] # 等价于 clear() 的用法

print(y)

# 示例三
x = [1,2,3,4,5,6]
x1 = [1,2,3,4,5]

del x[::2] # 它删除了，第二、第三、第四个元素
del x1[::2]

print(x) # [2, 4, 6]
print(x1) # [2, 4]

# 这样写会报错
y = [1,2,3,4,5]

y[::2] = [] # ValueError: attempt to assign sequence of size 0 to extended slice of size 3

# `ValueError` 核心原因是：**在Python中，对列表进行步长不为1的切片（即“扩展切片”，这里 `y[::2]` 是步长为2的切片）赋值时，右侧赋值的序列长度，必须与左侧切片所选中的元素数量完全一致**，不允许“长度不匹配”的赋值操作。
```

**在Python中，对列表进行步长不为1的切片（即“扩展切片”，这里 `y[::2]` 是步长为2的切片）赋值时，右侧赋值的序列长度，必须与左侧切片所选中的元素数量完全一致**，不允许“长度不匹配”的赋值操作。

```py
# 左侧切片 y[::2], 输出：[1, 3, 5]
# 右侧赋值 []：是空列表，长度为 0；
# 0 ≠ 3，长度不匹配，因此Python抛出 `ValueError: attempt to assign sequence of size 0 to extended slice of size 3` 异常。

# 以下示例是正确的:
y = [1,2,3,4,5,6]

y[::2] = [10,12,16]

print(y) # [10, 2, 12, 4, 16, 6]
```

### 使用切片语法，快速实现：判断一个正整数是否是回文数

```py
x = '12321'

is_palindromic = x == x[::-1]

print("是回文数吗", is_palindromic) # 是回文数吗 True
```

#### 与字符串的形式，判断是否是回文数的复杂写法相比较

> 判断一个整数是否为回文数。
```py
x = int(input("请输入一个正整数:"))
if x < 0 or (x % 10 == 0 and x != 0):
    print("不是回文数.")
else:
    revertedNumber = 0
    while x > revertedNumber:
        revertedNumber = revertedNumber * 10 + x % 10
        x //= 10

    if x == revertedNumber or x == revertedNumber // 10:
        print("是回文数.")
    else:
        print("不是回文数.")
```

**写法上，大大简化了**

### 特殊记忆

```py
# 特别注意!!!
print(nums.sort()) # 错误写法， 错误写法， 会输出: None
```


### 需要手写部分

[](https://fishc.com.cn/forum.php?mod=forumdisplay&fid=243&filter=typeid&typeid=398)