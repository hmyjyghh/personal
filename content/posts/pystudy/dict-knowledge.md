## 序列

> 包含：字符串、List、字典

## 字典

### 1. 几种创建字典的方式

```py
a = {"name": "test", "age": 18}
b = dict(吕布="口口布", 关羽="关习习", 刘备="刘Baby")
c = dict([("吕布", "口口布"),("关羽", "关习习"),("刘备", "刘Baby")])
d = dict({"吕布":"口口布","关羽":"关习习","刘备":"刘Baby"})
e = dict({"吕布":"口口布","关羽":"关习习"}, 刘备="刘Baby") # 混合写法，这里的刘备，不能加双引号， 参考b 的写法
```

### 2. 字典中，特殊的写法: fromkeys(iterable[, values])

> 快速初始化一个字典

```py
d = dict.fromkeys("Test", 666)

print(d) # {'T': 666, 'e': 666, 's': 666, 't': 666}
```

### 3. 字典中的删除，pop(), 跟list 里面用法，基本一致

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

print(d.pop("sex")) # 删除指定key，并返回该元素对应的值

# 如果pop 一个，不存在的key, 就会报错，可以给个默认值，作为：容错

d.pop("gender", "这个key不存在") # 由于不存在 gender 这个键, 所以会返回: 这个key不存在

d.popitem()

del d["gender"]
del d
```

### 4. 字典中的修改

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

d["name"] = "寒梦又见远"

# 如果想要同时修改多个键值对, 使用 update

d.update({"age": 20, "sex": "woman"})
```

### 5. 字典中的查 或者叫：读取某个key 的值

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

d["name"]
d["age"]

# 使用get读取

d.get("age", "默认值") # 还支持给默认值

# d.setdefault("age", "code") # 因为字典中存在，age 属性，所以不做修改
d.setdefault("C", "code") # # 因为字典中不存在，C 属性，所以 会添加一个C属性，且值为: code

# {'name': '寒梦', 'age': 18, 'sex': '女', 'C': 'code'}
```

### 6. 字典中的清空操作

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

d.clear()

print(d) # 会变成一个 {}, 空字典
```

### 7. 字典中

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

d.clear()

print(d) # 会变成一个 {}, 空字典
```

### 8. 字典中的三大核心方法

- items()、keys()、values(), 分别用于获取字典的键值对、键和值

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

print(f"d.items()", d.items()) # dict_items([('name', '寒梦'), ('age', 18), ('sex', '女')])
print(f"d.keys()", d.keys()) # dict_keys(['name', 'age', 'sex'])
print(f"d.values()", d.values()) # dict_values(['寒梦', 18, '女'])
```

### 9. 字典中的 copy() 和 

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

e = d.copy()
```

### 10. 使用len 获取字典中，键值对的数量

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

print(len(d)) # 3
```

### 11. 字典中，使用 in 、 not in
```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

print('name' in d) # True

print('sex' not in d) # False
```


### 12. 将字典转换为 list

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

print(list(d)) # ['name', 'age', 'sex'], 相当于是: list(d.keys())

print(list(d.keys()))

print(list(d.values()))
```

### 13. iter() 函数也可以作用于字典

```py
d = {"name": "寒梦", "age": 18, "sex": "女"}

print(list(d.values()))

e = iter(d)

print(next(e))
print(next(e))
print(next(e))
print(next(e)) # 此时属性已经执行完了，会输出: StopIteration 异常
```

### 14. 字典的嵌套

- 联想深层对象

### 15. 字典的高阶用法: 字典推导式

```py
d = {'a':1, 'b':2, 'c':3, 'd':6}

new_d = {v:k for k,v in d.items()}

print(new_d) # {1: 'a', 2: 'b', 3: 'c', 6: 'd'}

# 加入条件判断
d = {'a':666, 'b':56, 'c':20, 'd':66}

new_d = {v:k for k,v in d.items() if v > 56}
{666: 'a', 66: 'd'}

# 结合一些函数使用

d = {x:ord(x) for x in 'hmyjy'}

print(d) # {'h': 104, 'm': 109, 'y': 121, 'j': 106}


# 迷惑题目!!! 右侧的for 循环，输出的最后一个值，作为了最终的赋值

d = {x:y for x in [1,3,5] for y in [2,4,6]}

print(d) # {1: 6, 3: 6, 5: 6}
```
