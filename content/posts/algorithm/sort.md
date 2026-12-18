## 排序算法
### 一、快速排序
快速排序的基本思想：通过一趟排序将待排记录分隔成独立的两部分，其中一部分记录的关键字均比另一部分的关键字小，则可分别对这两部分记录继续进行排序，以达到整个序列有序。

#### 算法描述
1. 首先，从数组中选择中间一项作为主元。

2. 创建两个指针，左边一个指向数组第一个项，右边一个指向数组最后一个项。移动左指 针直到我们找到一个比主元大的元素，接着，移动右指针直到找到一个比主元小的元素，然后交 换它们，重复这个过程，直到左指针超过了右指针。这个过程将使得比主元小的值都排在主元之 前，而比主元大的值都排在主元之后。这一步叫作划分操作。

3. 接着，算法对划分后的小数组(较主元小的值组成的子数组，以及较主元大的值组成的 子数组)重复之前的两个步骤，直至数组已完全排序。



#### 代码实现(Python)

#### 代码实现1
```python
def quick_sort(arr):
    # 边界条件：数组长度小于等于1时直接返回
    if len(arr) <= 1:
        return arr
    
    # 选择中间位置作为基准索引
    pivot_index = len(arr) // 2
    # 取出基准值（JS的splice对应Python的pop，会修改原数组）
    pivot = arr.pop(pivot_index)
    
    # 初始化左右数组
    left = []
    right = []
    
    # 遍历剩余元素，划分左右
    for element in arr:
        if element < pivot:
            left.append(element)
        else:
            right.append(element)
    
    # 递归排序左右数组，然后拼接结果
    return quick_sort(left) + [pivot] + quick_sort(right) # 递归调用栈


# 测试示例
if __name__ == "__main__":
    # 测试数组
    test_arr = [3, 6, 8, 10, 1, 2, 1]
    # 执行快速排序
    sorted_arr = quick_sort(test_arr)
    # 输出结果
    print("排序前:", [3, 6, 8, 10, 1, 2, 1])
    print("排序后:", sorted_arr)
```


#### 代码实现1---简化写法
```python
def quick_sort(arr):
    # 边界条件：数组长度小于等于1时直接返回
    if len(arr) <= 1:
        return arr
    
    # 选择中间位置作为基准索引
    pivot_index = len(arr) // 2
    # 取出基准值（JS的splice对应Python的pop，会修改原数组）
    pivot = arr.pop(pivot_index)
    
    # 初始化左右数组
    # left = []
    # right = []
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x >= pivot]
    
    # 递归排序左右数组，然后拼接结果
    return quick_sort(left) + [pivot] + quick_sort(right) # 递归调用栈
```

#### 复杂度

- **时间复杂度**
  - 最坏：O(n²)
  - 平均：O(n log n)
  - 最好：O(n log n)

- **空间复杂度**
  - 平均：O(n log n)（因为递归栈 O(log n) + 每层数组存储 O(n) × 深度 O(log n) 主导）
  - 最坏：O(n²)（递归深度 O(n)，且每层数组存储）


#### 额外说明
如果想要优化空间复杂度，可改用「原地快排」（通过交换元素替代 left/right 数组），此时空间复杂度的主导项变为递归栈（平均 O(log n)，最坏 O(n)）；
如果想要优化时间复杂度的最坏情况，可改用「随机基准」或「三数取中法」（选首/中/尾三个元素的中位数作为基准），避免有序数组退化成 O(n²)。



### 二. 归并排序

归并排序是一种分治算法。其思想是将原始数组切分成较小的数组，直到每个小数组只有一个位置，接着将小数组归并成较大的数组，直到最后只有一个排序完毕的大数组。

### 算法复杂度总结

![sort](/assets/images/algo/sort/sort.png)





[参考链接](https://juejin.cn/post/6983226345471868959)


