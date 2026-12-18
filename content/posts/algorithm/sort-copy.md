## 排序算法

### 一、前置知识

#### 两数交换

1. 常规操作：用临时变量`temp`保存值
```js
function swap(arr, indexA, indexB) {
  let temp;
  temp = indexA
  indexA = indexB
  indexB = temp
}
```

2. 基于ES6解构赋值
```js
function swap(arr, indexA, indexB) {
  [arr[indexA], arr[indexB]] = [arr[indexB], arr[indexA]];
}
```

### 二、冒泡排序 Bubble Sort
冒泡排序是一种交换排序，它的基本思想是：两两比较相邻记录的关键字，如果反序则交换，直到没有反序的记录为止。

算法描述

1. 从头开始，比较前后两个元素的大小，反序则交换，直到将最大元素置于末位；

2. 末位已经确定，继续比较剩下n-1个元素，重复步骤1的操作，第二大元素确定；

3. 重复以上操作。

#### 代码实现

```js
function bubbleSort(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    for (let j = 0; j < i; j++) {
      if (arr[j] > arr[j + 1]) {
        swap(arr, j, j + 1);
      }
    }
  }
  return arr;
}
```

#### 传入第二个参数控制升序与降序？

```js
function bubbleSort(arr, compareFunc) {
  for (let i = arr.length - 1; i > 0; i--) {
    for (let j = 0; j < i; j++) {
      if (compareFunc(arr[j], arr[j + 1]) > 0) {
        swap(arr, j, j + 1);
      }
    }
  }
  return arr;
}
```

算法属性
1. 稳定

2. 时间复杂度 O(n²)

3. 空间复杂度 O(1)

### 三、选择排序（Selection Sort）

选择排序(Selection-sort) 是一种简单直观的排序算法。大致的思路是找到数据结构中的最小值并将其放置在第一位，接着找到第二小的值并将其放在第二位，以此类推

#### 代码实现

```js
// 使用一个最小索引变量记住每一趟遍历比较中的最小值所处索引
function selectSort(arr){
  let len = arr.length,indexMin;
  for(let i = 0; i < len - 1; i++){
    indexMin = i
    for(let j = i; j < len;j++){
      if(arr[indexMin] > arr[j]){
        indexMin = j
      }
    }
    [arr[i], arr[indexMin]]= [arr[indexMin],arr[i]]
  }
  return arr
}
```

#### 算法属性
1. 不稳定

2. 时间复杂度 O(n²)

3. 空间复杂度 O(1)

#### 选择排序为啥是不稳定排序？

比如：A 90、B 90、C 80

第一趟排序会将C与A替换，得到CBA

稳定的排序算法应该是CAB。

### 四、插入排序（Insertion Sort）

插入排序（Insertion-Sort） 的算法描述是一种简单直观的排序算法。它的工作原理是通过构建有序序列，对于未排序数据，在已排序序列中从后向前扫描，找到相应位置并插入。

#### 算法描述
1. 从第一个元素开始，该元素可以认为已经被排序；

2. 取出下一个元素，在已经排序的元素序列中从后向前扫描；

3. 如果该元素（已排序）大于新元素，将该元素移到下一位置；

4. 重复步骤3，直到找到已排序的元素小于或者等于新元素的位置；

5. 将新元素插入到该位置后；

6. 重复步骤2~5。

#### 代码实现

```js
function insertionSort(arr) {
  let len = arr.length;
  let preIndex, current;
  for (let i = 1; i < len; i++) {
    preIndex = i - 1;
    current = arr[i];
    while (preIndex >= 0 && arr[preIndex] > current) {
      arr[preIndex + 1] = arr[preIndex];
      preIndex--;
    }
    arr[preIndex + 1] = current;
  }
  return arr;
}
```

#### 算法属性

* 稳定

* 时间复杂度 O(n²)

* 空间复杂度 O(1)

### 五、归并排序（Merge Sort）

归并排序是一种分治算法。其思想是将原始数组切分成较小的数组，直到每个小数组只有一 个位置，接着将小数组归并成较大的数组，直到最后只有一个排序完毕的大数组。

#### 算法描述
* 分解（Divide）：将n个元素分成个含n/2个元素的子序列。

* 解决（Conquer）：用合并排序法对两个子序列递归的排序。

* 合并（Combine）：合并两个已排序的子序列已得到排序结果。

#### 代码实现

```js
function mergeSort(arr){
  let len = arr.length
  if(len === 1) return arr;
  let min = Math.floor(len / 2),
  left = arr.slice(0,min),
  right = arr.slice(min,len);
  return merge(mergeSort(left),mergeSort(right))
}

function merge(left,right) {
  let result = [];
  while(left.length>0 && right.length>0){
    if(left[0]>=right[0]){
      result.push(right.shift());
    }else{
      result.push(left.shift());
    }
  }
  while(left.length){
    result.push(left.shift());
  }
  while(right.length){
    result.push(right.shift());
  }
  return result;
}
```

#### 算法属性
* 稳定
* 时间复杂度 O(nlogn）
* 空间复杂度 O(1)


### 六、快速排序
快速排序的基本思想：通过一趟排序将待排记录分隔成独立的两部分，其中一部分记录的关键字均比另一部分的关键字小，则可分别对这两部分记录继续进行排序，以达到整个序列有序。

#### 算法描述
1. 首先，从数组中选择中间一项作为主元。

2. 创建两个指针，左边一个指向数组第一个项，右边一个指向数组最后一个项。移动左指 针直到我们找到一个比主元大的元素，接着，移动右指针直到找到一个比主元小的元素，然后交 换它们，重复这个过程，直到左指针超过了右指针。这个过程将使得比主元小的值都排在主元之 前，而比主元大的值都排在主元之后。这一步叫作划分操作。

3. 接着，算法对划分后的小数组(较主元小的值组成的子数组，以及较主元大的值组成的 子数组)重复之前的两个步骤，直至数组已完全排序。

4. 归并排序是一种分治算法。其思想是将原始数组切分成较小的数组，直到每个小数组只有一 个位置，接着将小数组归并成较大的数组，直到最后只有一个排序完毕的大数组。



#### 代码实现

```js
function quickSort(arr, left, right) {
  let len = arr.length,
    partitionIndex,
    left = typeof left != 'number' ? 0 : left,
    right = typeof right != 'number' ? len - 1 : right;
 
  if (left < right) {
    partitionIndex = partition(arr, left, right);
    quickSort(arr, left, partitionIndex-1);
    quickSort(arr, partitionIndex+1, right);
  }
  return arr;
}
 
function partition(arr, left ,right) {     // 分区操作
  let pivot = left,                      // 设定基准值（pivot）
      index = pivot + 1;
  for (var i = index; i <= right; i++) {
    if (arr[i] < arr[pivot]) {
      swap(arr, i, index);
      index++;
    }       
  }
  swap(arr, pivot, index - 1);
  return index - 1;
}
```

#### 代码实现2
```js
var quickSort = function(arr) {
	if (arr.length <= 1) return arr; //边界条件 

	var pivotIndex = Math.floor(arr.length / 2);
	var pivot = arr.splice(pivotIndex, 1)[0]; // 找到基准值  splice: 会改变原数组  如果仅删除一个元素，则返回一个元素的数组
	var left = [];
	var right = [];
	for (var i = 0; i < arr.length; i++) {
		if (arr[i] < pivot) {
			left.push(arr[i]);
		} else {
			right.push(arr[i]);
		}
	}
	return quickSort(left).concat([pivot], quickSort(right)); //递归
};
```

### 七、算法复杂度总结

![sort](/assets/images/algo/sort/sort.png)

> 转自：https://juejin.cn/post/6983226345471868959


