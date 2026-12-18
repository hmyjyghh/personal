## vue杂记

### 1. vue响应式原理简述

涉及到Vue中的3个核心类

1. Observer: 给对象的属性添加getter和setter, 用于**依赖收集**和**派发更新**
2. Dep: 用于收集当前响应式对象的依赖关系, 每个响应式对象都有一个dep实例. dep.subs = watcher[]. 当数据发生变更的时候，会通过dep.notify()通知各个watcher.
3. Watcher: 观察者对象，有 render watcher, computed watcher, user watcher

* 依赖收集

1. initState, 对computed属性初始化时,会触发 computed watcher 进行依赖收集

2. initState, 对监听属性初始化时,会触发 user watcher 进行依赖收集

3. render的时候, 会触发 render watcher 进行依赖收集

* 派发更新

Object.defineProperty.

1. 组件中对响应式数据进行了修改, 会触发setter逻辑

2. dep.notify()

3. 遍历所有subs, 调用每一个watcher的`update`方法

总结原理：

当创建vue实例的时候, vue会遍历data里的属性, 使用Object.defineProperty为每个属性增加getter和setter对数据的读取进行劫持.

getter: 依赖收集

setter: 派发更新

每个组件的实例都会有对应的watcher实例

### 2. diff算法

凡是涉及到虚拟DOM, 多半都会用到`diff`算法

同层比较，diff 的过程就是patch的过程，一边比较一边给真实的DOM打补丁. √

从 必要性、执行方式、高效性  三个方面去分析，如下：√

必要性: lifecycle.js --> mountComponent()  (为什么要使用diff算法？) √

- mountComponent() 是 $mount 时使用的

- 一个组件执行一次$mount, 一个组件就会创建一次Watcher()

- Watcher 实例 和  组件实例 是一一对应的

**组件中可能很多个data中key的使用** √

* 怎么确保是哪个key发生变化呢  这个时候diff算法就显得很重要了

* 界面中多个key出现变化的时候, 执行一次diff算法, 进行新旧两次虚拟DOM的比较, 比出来变化的地方

* 通过diff算法的比较，精确的得到变化的地方

第一个必要性: **一个组件，一个Watcher，为了精确的知道，在更新的时候谁发生了变化，所以我们需要使用diff 算法** √


执行方式: patch.js --> patchVnode()  √

- diff 算法的开始就在 patchVnode() , 整体策略: 深度优先， 同层比较 √ 

- 核心代码在586 行 (查找新旧节点是否存在孩子) 

**开始比较** 

- 双方都有孩子 √ 

  - 比孩子, updateChildren()

- 新节点有孩子 √

  - 创建孩子并追加

- 老节点有孩子 √

  - 删除即可, removeVnodes()  removeChild

- 新旧2个节点 都没有孩子

  - 双方都是文本节点，更新文本


高效性: patch.js --> updateChildren()  √√√  (算法的核心, 优化点)

初始化四个指针， 首尾2侧相互比较

- 如果新旧节点开始相同， 则递归遍历其子节点

- 如果新旧节点结束相同， 则递归遍历其子节点

- 如果新节点的开始  和 旧节点的结束相同， 则将旧节点的结束放在旧节点的开始的前面

- 如果新节点的结束  和 旧节点的开始相同， 则将旧节点的开始 放在旧节点结束的后面

- 如果前面几个条件都不满足， 则将新节点的子节点的数组遍历， 拿到旧节点的数组中去找


旧：2 3 4 5

新：3 4 5 2


首先，我们拿到新旧节点的数组，然后初始化四个指针，分别指向新旧节点的开始位置和结束位置，进行两两对比，

- 若是新旧节点开始相同，则都向后面移动，

- 若是新旧结尾节点相匹配，则都前移指针。

- 若是新开始节点和旧结尾节点匹配上了，则会将旧的结束节点移动到旧的开始节点前。

- 若是 新的结束节点 和 旧节点开始相相同，则会将旧开始节点移动到旧结束节点的后面。

- 若是上述节点都没配有匹配上，则会进行一个兜底逻辑的判断，判断开始节点是否在旧节点中，若是存在则复用，若是不存在则创建。

- 最终跳出循环，进行裁剪或者新增，若是旧的开始节点小于旧的结束节点，则会删除之间的节点，反之则是新增新的开始节点到新的结束节点。


vue算法的核心思想：

给前序后序2个指针,把2边该裁剪的裁剪，让它整个计算的空间变小，然后再通过双指针的方式去把中间差量的部分找出来，要么是增加，要么是删除，剩下的就是只需要移动的部分，需要移动的部分，再利用最长上升子序列的办法，去找出最大长度地不需要动的地方找出来，再把该需要动的地方 该insert 的insert，整个过程就完了。


首先，我们拿到新旧节点的数组，然后初始化四个指针，分别指向新旧节点的开始位置和结束位置，进行两两对比，若是 新的开始节点和旧开始节点相同，则都向后面移动，若是结尾节点相匹配，则都前移指针。若是新开始节点和旧结尾节点匹配上了，则会将旧的结束节点移动到旧的开始节点前。若是旧开始节点和新的结束节点相匹配，则会将旧开始节点移动到旧结束节点的后面。若是上述节点都没配有匹配上，则会进行一个兜底逻辑的判断，判断开始节点是否在旧节点中，若是存在则复用，若是不存在则创建。最终跳出循环，进行裁剪或者新增，若是旧的开始节点小于旧的结束节点，则会删除之间的节点，反之则是新增新的开始节点到新的结束节点。


[vue源码解析之diff原理](https://juejin.cn/post/6881907432541552648#heading-1)

#### dom操作

- insertBefore 

- nextSibling

- removeChild  ---- removeVnodes

- createElement ---- createElm


#### 参考资料
- [vue diff算法1](https://juejin.cn/post/6881907432541552648#heading-1)

- [vue diff算法2](https://blog.csdn.net/qq2276031/article/details/106407647)

- [vue diff算法3](https://juejin.cn/post/7013193754349666335)


### 3. 计算属性的实现原理

```js
computed: {
  test() {

  }
}
```

computed watcher, 计算属性的监听器

computed watcher 持有一个dep实例, 通过`dirty`属性标记计算属性是否需要重新求值.

当computed的依赖值发生改变的时候, 就会通知订阅的watcher进行更新, 对于computed watcher 会将`dirty`属性标记为true, 并且进行计算属性方法的调用.

**1. computed 所谓的缓存是指什么?**

计算属性是基于它的响应式依赖进行缓存的, 只有依赖发生改变的时候, 才会重新求值.

**2. 那computed缓存存在的意义是什么?**

比如计算属性内部的操作非常的耗时, 遍历一个极大的数组, 计算一次可能要耗时 1s

```js
// 这个数组长度为10万
let arr = [
  {
    id: '001'
  },
  ......
]
data() {
  return {
    id: 1
  }
},
computed: {
  test() {
    arr.forEach(item => {
      return item.id == this.id
    })
  }
}
```

3. 以下情况, computed 可以监听到数据的变化吗?

```js
template 中 有  {{ storageMsg }}

computed: {
  storageMsg() {
    return sessionStorage.getItem("xxx")
  }
}

created() {
  sessionStorage.setItem("xxx", Math.random())
}

or

onClick() {
  sessionStorage.setItem("xxx", Math.random()*10 + 1)
}
```

答案是: 不会

因为：computed 只能监听到在data中声明过, 是响应式数据的变化.

### 4. Vue.nextTick实现原理

基于事件循环实现

`nextTick` 是 `Vue` 提供的 异步更新队列机制，确保回调在 DOM 更新后执行，底层依赖 `微任务（优先）`或`宏任务`。

```js
// Vue 2.x 的 nextTick 实现
const callbacks = []; // 回调队列
let pending = false; // 标记是否已经有任务在等待执行

function flushCallbacks() {
  pending = false;
  const copies = callbacks.slice(0);
  callbacks.length = 0;
  for (let i = 0; i < copies.length; i++) {
    copies[i]();
  }
}

export function nextTick(cb, ctx) {
  callbacks.push(() => {
    if (cb) {
      try {
        cb.call(ctx);
      } catch (e) {
        console.error(e);
      }
    }
  });

  if (!pending) {
    pending = true;
    // 优先使用微任务，降级到宏任务
    if (typeof Promise !== 'undefined') {
      Promise.resolve().then(flushCallbacks);
    } else if (typeof MutationObserver !== 'undefined') {
      // 降级到 MutationObserver（微任务）
      const observer = new MutationObserver(flushCallbacks);
      const textNode = document.createTextNode(String(counter));
      observer.observe(textNode, { characterData: true });
      textNode.data = String((counter + 1) % 2);
    } else {
      // 最终降级到 setTimeout（宏任务）
      setTimeout(flushCallbacks, 0);
    }
  }
}
```

- 解析
nextTick的实现方式
 - ‌Promise‌：如果当前环境支持Promise，Vue会使用Promise.then和Promise.resolve来实现nextTick。回调函数会被包装在一个Promise的then方法中，并在当前任务执行完毕后，将Promise放入微任务队列中‌。
 - ‌MutationObserver‌：如果环境支持MutationObserver，Vue会使用它来实现nextTick。MutationObserver可以监听DOM变化，当DOM更新完成后，通过回调函数执行相关操作‌。
 - ‌setTimeout(0)‌：如果上述方法不可用，Vue会回退到使用setTimeout(fn, 0)，虽然这不是最优的选择，但在不支持Promise和MutationObserver的环境下是一种可行的替代方案‌。

> nextTick 既可以是宏任务也可以是微任务，具体取决于运行时的浏览器环境和API的支持情况。

> Vue 不会在每次数据变化时立即更新 DOM，而是 批量更新（减少不必要的渲染）。


> Vue3	仅用 Promise

```js
// Vue 3 的 nextTick 实现
const resolvedPromise = Promise.resolve();
export function nextTick(fn) {
  return fn ? resolvedPromise.then(fn) : resolvedPromise;
}
```

- 完全基于 Promise（现代浏览器都支持，无需降级）。

- 返回 Promise，可以链式调用：

```js
await nextTick();
console.log('DOM updated!');
```


**一般什么时候用到nextTick呢?**

在数据变化后要执行某个操作, 但是这个操作依赖因你数据改变而改变的dom, 这个操作就应该被放到nextTick回调中.

```js
<template>
 <div v-if="loaded" ref="test"></div>
</template>

async showDiv() {
  this.loaded = true;
  await Vue.nextTick();
  this.$refs.test.xxx();
}
```

### 5. vue双向绑定原理

### 整体原理概述
Vue 的双向数据绑定主要基于 Object.defineProperty() 方法（Vue 3 中使用 Proxy）来实现数据劫持，结合`发布 - 订阅模式`来完成数据和视图的同步更新。具体流程如下：
1. **数据劫持**：对数据对象的属性进行劫持，当属性值发生变化时能触发相应的更新操作。
2. **依赖收集**：在模板编译过程中，收集数据的依赖，即哪些地方使用了这些数据。
3. **发布 - 订阅模式**：当数据发生变化时，通知所有依赖更新视图。

### 详细实现步骤

#### 1. 数据劫持
在 Vue 2 中，使用 `Object.defineProperty()` 方法来劫持数据对象的属性。示例代码如下：
```javascript
function defineReactive(obj, key, val) {
  Object.defineProperty(obj, key, {
    enumerable: true,
    configurable: true,
    get() {
        console.log(`get ${key}: ${val}`);
        return val;
    },
    set(newVal) {
        if (newVal !== val) {
            console.log(`set ${key}: ${newVal}`);
            val = newVal;
            // 数据变化时通知更新视图
        }
    }
  });
}

const data = {
    message: 'Hello, Vue!'
};

defineReactive(data, 'message', data.message);

// 读取数据
console.log(data.message);

// 修改数据
data.message = 'Hello, World!';
```
在上述代码中，`defineReactive` 函数对 `data` 对象的 `message` 属性进行了劫持，当读取或修改该属性时，会触发相应的 `getter` 和 `setter` 方法。

#### 2. 依赖收集
依赖收集是指在模板编译过程中，记录哪些地方使用了数据对象的属性。在 Vue 中，使用 `Dep` 类来管理依赖。示例代码如下：
```javascript
class Dep {
  constructor() {
    this.subs = [];
  }

  addSub(sub) {
    this.subs.push(sub);
  }

  notify() {
    this.subs.forEach(sub => sub.update());
  }
}

class Watcher {
  constructor(vm, expOrFn, cb) {
    this.vm = vm;
    this.expOrFn = expOrFn;
    this.cb = cb;
    this.value = this.get();
  }

  get() {
    Dep.target = this;
    const value = this.vm[this.expOrFn];
    Dep.target = null;
    return value;
  }

  update() {
    const oldValue = this.value;
    this.value = this.get();
    this.cb.call(this.vm, this.value, oldValue);
  }
}

function defineReactive(obj, key, val) {
  const dep = new Dep();
  Object.defineProperty(obj, key, {
    enumerable: true,
    configurable: true,
    get() {
      if (Dep.target) {
        dep.addSub(Dep.target);
      }
      return val;
    },
    set(newVal) {
      if (newVal !== val) {
        val = newVal;
        dep.notify();
      }
    }
  });
}
```
在上述代码中，`Dep` 类用于管理依赖，`Watcher` 类用于订阅数据的变化。当读取数据时，会将 `Watcher` 实例添加到 `Dep` 的依赖列表中；当数据发生变化时，会通知所有依赖更新。

#### 3. 发布 - 订阅模式
当数据发生变化时，会触发 `setter` 方法，在 `setter` 方法中调用 `Dep` 的 `notify` 方法，通知所有依赖更新视图。示例代码如下：
```javascript
const data = {
  message: 'Hello, Vue!'
};

defineReactive(data, 'message', data.message);

const updateView = (newValue, oldValue) => {
  console.log(`View updated: ${oldValue} -> ${newValue}`);
};

const watcher = new Watcher(data, 'message', updateView);

// 修改数据
data.message = 'Hello, World!';
```
在上述代码中，当修改 `data.message` 的值时，会触发 `setter` 方法，进而通知 `Watcher` 更新视图。

### Vue 3 中的变化
在 Vue 3 中，使用 `Proxy` 来代替 `Object.defineProperty()` 进行数据劫持，`Proxy` 可以劫持整个对象，并且可以监听对象属性的新增和删除，使用起来更加方便。示例代码如下：
```javascript
const reactive = (target) => {
  return new Proxy(target, {
    get(target, key) {
        console.log(`get ${key}: ${target[key]}`);
        return target[key];
    },
    set(target, key, value) {
        if (target[key] !== value) {
            console.log(`set ${key}: ${value}`);
            target[key] = value;
            // 数据变化时通知更新视图
        }
        return true;
    }
  });
};

const data = {
  message: 'Hello, Vue 3!'
};

const reactiveData = reactive(data);

// 读取数据
console.log(reactiveData.message);

// 修改数据
reactiveData.message = 'Hello, World!';
```
通过以上步骤，Vue 实现了数据和视图的双向绑定。

#### 具体的实现原理
1. new Vue() 执行初始化, 对data通过Object.defineProperty进行响应化处理, 这个过程发生在Observer中, 每个key都会有一个dep实例来存储Watcher实例数组.
2. 对模板进行编译时, v-开头的关键词作为指令解析, 找到动态绑定的数据, 从data中获取数据并初始化视图, 这个过程发生在Compiler里, 如果遇到了v-model, 就监听input事件, 更新data对应的数据.
3. 在解析指令的过程中, 会定义一个更新函数和Watcher, 之后对应的数据变化时, Watcher会调用更新函数, new Watcher的过程中会去读取data的key, 触发getter的依赖收集, 将对应的Watcher添加到dep里。
4. 将来data中的数据一旦发生变化, 会首先找到对应的dep, 通知所有的Watcher执行更新函数.

管理依赖：每个响应式数据的属性都会关联一个 Dep 实例，用于收集所有依赖该属性的 Watcher（即“谁在用这个数据”）。

通知更新：当数据变化时，Dep 负责通知所有依赖它的 Watcher 执行更新。

Dep: 发布者， Watcher：订阅者， 发布订阅模式

### 6. 虚拟DOM以及其优缺点

* 提供与真实dom节点所对应的虚拟节点vnode
* 将虚拟节点vnode和旧虚拟节点oldVnode进行对比, 然后更新视图.

#### 优点:

1. 回答这个即可

跨平台,减少DOM操作，批量更新

1. 保证性能的下限

在不进行手动优化的前提下, 也能提供过的去的性能.

2. 无需手动操作dom

3. 跨平台

4. 本质是js对象, 可以很方便的跨平台, 比如服务端渲染, uniapp


1. 减少DOM操作，批量更新
2. 本质是js 对象，跨平台， 这使得 Vue 可以将虚拟 DOM 渲染到不同的平台上，
  - 如浏览器、原生应用（通过 Vue Native 等）、服务器端（SSR）等。
  - 只需要为不同的平台实现相应的渲染器，就可以将虚拟 DOM 转换为该平台所需要的视图。


#### 虚拟DOM 是怎么提高更新效率的

1. 减少直接操作真实 DOM
真实 DOM 的操作代价高昂，每次对其进行修改都会触发浏览器的重排（reflow）和重绘（repaint）。

2. Diff 算法对比差异
当数据发生变化时，框架会生成新的虚拟 DOM 树，然后通过 Diff 算法将新的虚拟 DOM 树与旧的虚拟 DOM 树进行对比，找出两者之间的差异。Diff 算法遵循一些特定的规则来高效地找出差异，以 Vue 为例，其主要规则如下：

- 同层比较：只比较同一层级的节点，不会跨层级比较。因为在实际开发中，跨层级的 DOM 节点移动操作相对较少，同层比较可以大大减少比较的复杂度。例如，有两个嵌套的列表，Diff 算法会分别比较外层列表和内层列表的节点，而不会将外层列表的节点与内层列表的节点进行比较。
- 节点类型比较：如果两个节点的类型不同（如一个是` <div> `节点，另一个是` <p> `节点），则直接认为这两个节点不同，会直接替换旧节点。
- key 值比较：当列表中的元素有唯一的 key 值时，Diff 算法可以根据 key 值来快速识别哪些元素被添加、删除或移动了。例如，在一个待办事项列表中，每个事项都有一个唯一的 id 作为 key，当某个事项被删除时，Diff 算法可以根据 key 快速定位到该事项并进行相应的处理。

3. 批量更新真实 DOM
在找出虚拟 DOM 树的差异后，框架会将这些差异批量应用到真实 DOM 上，而不是每次发现一个差异就立即更新一次真实 DOM。这样可以减少浏览器的重排和重绘次数，提高更新效率。例如，当你在一个循环中多次修改数据时，Vue 会等到循环结束后，将所有的变化合并成一次更新操作，然后一次性更新真实 DOM。

#### 缺点:

1. 首次渲染大量dom的时候, 由于多了一层虚拟DOM的计算, 会比innerHTML的插入速度慢.

2. 做一些针对性的优化的时候, 真实dom的操作还是更快一点的.

## 手写一个简单的vue, 实现响应式更新以及模板编译

### 1. 首先新建一个目录

* index.html 主页面
* vue.js Vue主文件
* compiler.js 编译模板, 解析指令: v-model v-html v-text v-on:click
* dep.js 收集依赖
* observer.js 数据劫持
* watcher.js 监听数据变化

### 2. index.html内容
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>手写实现简单的vue渲染</title>
</head>
<body>
  <div id="app">

  </div>
  <script src="./index.js" type="module"></script>
</body>
</html>
```

### 3. 初始化Vue class
```js
/**
 * new Vue初始化
 * 包括vue构造函数, 接收各种配置参数等
 */

export default class Vue {
  constructor(options = {}) {
    this.$options = options
    this.$data = options.data
    this.$methods = options.methods

    // 调用 initRootElement(options)
    this.initRootElement(options)
  }

  /** 
   * 获取根元素, 并存储到vue实例。简单检查一下传入的el是否合规.
   */
  initRootElement(options) {
    if(typeof options.el === 'string') { // 假设为 id 或者 class 
      this.$el = document.querySelector(options.el)
    }else if(options.el instanceof HTMLElement) { // 用户直接传的是html实例
      this.$el = options.el
    }

    // 还是会有其他的情况  用户不按照要求的格式传参  直接报错 
    // 兜底

    if(!this.$el) {
      throw new Error("传入的el不合法, 请传入css selector或者HtmlElement")
    }
  }

}
```

### 4. 验证一下 index.js new Vue 实例化
```js
import Vue from './vue.js'

const vm = new Vue({
  el: '#app',
  data: {
    msg: 'hello ghh'
  },
  methods: {
    onclick() {
      console.log('111', );
    }
  }
})

console.log(vm);
```

### 5. vue里面可以通过this来获取data里的属性. 实现
```js
_proxyData(data) {
  Object.keys(data).forEach((key) => {
    Object.defineProperty(this, key, {
      enumerable: true,
      configurable: true,
      get() {
        return data[key]
      },
      set(newValue) {
        if (newValue === data[key]) return // 如果值没有发生变化 则无需任何操作

        data[key] = newValue
      },
    })
  })
}
```

### 6. 声明几个核心类

写好注释, 对于这种外界可能会引用的方法， 采用jsDoc 的注释的这种方式 
```js
// jsDoc 注释:
/** */
```
* dep.js

```js
export default class Dep {
  constructor() {
    /** 存储所有的观察者 */
    this.subs = []
  }

  /** 添加观察者 */
  addSub() {

  }

  /** 发送通知 */
  notify() {

  }
}
```

* observer.js
```js
export default class Observer {
  constructor(data) {
    this.traverse(data)
  }

  /** 递归遍历data里的所有属性 */
  traverse(data) {

  }

  /** 给传入的数据设置 getter/setter */
  defineReactive(obj, key, val) {
    // TODO 递归遍历
  }
}
```

* watcher.js
```js
export default class Watcher {
  constructor(vm, key, cb) { 
    
  }

  /** 当数据变化的时候更新视图 */
  update() {
    
  }
}
```

* compiler.js
```js
export default class Compiler {
  constructor(vm) { // 当前的vue实例 vm
    this.compile(vm.$el)
  }

  /** 编译模板 */
  compile(el) {

  }
}
```

### 7. 在vue.js 里面引入observer.js 和 compiler.js
- 在vue初始化的时候, 一定要给data里的所有数据加上监听, 去劫持他们
- compiler: 要去解析模板上的各种指令

```js
import Observer from './observer.js'
import Compiler from './compiler.js'
```

* 在vue.js 里使用
```js
// 在vue.js中的constructor()函数里面实例化observer 和 compiler

// 实例化observer对象, 监听数据变化
new Observer(this.$data)

// 实例化compiler对象, 解析指令和模板表达式
new Compiler(this)
```

### 8. dep.js的实现
```js
/**
 * 发布订阅的模式
 * 存储所有观察者, watcher
 * 每个watcher都有一个update方法
 * 通知subs里的每个watcher实例, 触发update方法
 */

export default class Dep {
  constructor() {
    /** 存储所有的观察者 */
    this.subs = []
  }

  /** 添加观察者 */
  addSub(watcher) {
    if(watcher && watcher.update) {
      this.subs.push(watcher)
    }
  }

  /** 发送通知 */
  notify() {
    this.subs.forEach(watcher => {
      watcher.update()
    })
  }
}
```
* 衍生的几个问题
1. Dep 在哪里实例化? 在哪里addSub?
2. Dep.notify 在哪里调用?

### 9. watcher.js的实现
```js
import Dep from './dep.js'

export default class Watcher {
  /**
   * 
   * @param {*} vm  vm实例
   * @param {*} key data中的属性名
   * @param {*} cb  负责更新视图的回调函数
   */
  constructor(vm, key, cb) { 
    // 把数据存储下
    this.vm = vm
    this.key = key
    this.cb = cb

    Dep.target = this

    // 触发get方法, 在get方法里会去做一些操作
    this.oldValue = vm[key] // this.msg

    Dep.target = null // 用完之后清空 交给其他watcher继续使用
  }

  /** 当数据变化的时候更新视图 */
  update() {
    let newValue = this.vm[this.key]
    if(this.oldValue === newValue) return

    this.cb(newValue)
  }
}
```
* 衍生的问题
1. watcher初始化获取oldValue的时候, 会去做一些什么操作?
2. 通过vm[key]获取oldValue前, 为什么需将当前的实例挂在Dep上, 用完之后为什么又要置为null
3. update方法是在什么时候执行的

### 10. compiler.js的实现
```js
import Watcher from "./watcher.js"

export default class Compiler {
  constructor(vm) { // 当前的vue实例 vm
    this.el = vm.$el
    this.vm = vm
    this.methods = vm.$methods
    this.compile(vm.$el)
  }

  /** 编译模板 */
  compile(el) {
    const childNodes = el.childNodes // NodeList
    Array.from(childNodes).forEach(node => {
      // 判断是文本节点 还是元素节点

      // 文本节点
      if(this.isTextNode(node)) {
        this.compileText(node)
      } else if(this.isElementNode(node)) {
        // 元素节点
        this.compileElement(node)
      }
      // 有子节点 递归调用
      if(node.childNodes && node.childNodes.length > 0) {
        this.compile(node)
      }
    })
  }

  

  compileElement(node) {
    if(node.attributes.length) {
      Array.from(node.attributes).forEach(attr => {
        // 遍历元素节点的所有属性
        const attrName = attr.name // v-model="msg" v-html v-on:click
        if(this.isDirective(attrName)) {
          let directiveName = attrName.indexOf(':') > -1 ? attrName.substr(5) : attrName.substr(2)
          let key = attr.value // msg
          // TODO 更新元素节点
          this.update(node, key, directiveName)
        }
      })
    }

  }
  

  compileText(node) {
    // {{ msg }}
    const reg = /\{\{(.+?)\}\}/g
    const value = node.textContent

    if(reg.test(value)) {
      const key = RegExp.$1.trim() // msg
      console.log('key', key);
      node.textContent = value.replace(reg, this.vm[key])

      new Watcher(this.vm, key, (newValue) => {
        node.textContent = newValue
      })
    }
  }

  update(node, key, directiveName) {
    // v-model v-text v-html v-on:click
    const updateFn = this[directiveName + 'Updater']
    updateFn && updateFn.call(this, node, this.vm[key], key, directiveName)
  }

  /** 解析v-text */
  textUpdater(node, value, key) {
    node.textContent = value
    new Watcher(this.vm, key, (newValue) => {
      node.textContent = newValue
    })
  }

  /** 解析v-model */
  modelUpdater(node, value, key) {
    node.value = value
    new Watcher(this.vm, key, (newValue) => {
      node.value = newValue
    })

    node.addEventListener('input', () => {
      this.vm[key] = node.value
    })
  }

  /** 解析v-click */
  clickUpdater(node, value, key, directiveName) {
    console.log('directiveName', directiveName, key, this.methods);
    node.addEventListener(directiveName, this.methods[key])
  }

  /** 解析v-html */
  htmlUpdater(node, value, key) {
    node.innerHTML = value
    new Watcher(this.vm, key, (newValue) => {
      node.innerHTML = newValue
    })
  }

  /** 判断是否是文本节点 */
  isTextNode(node) {
    return node.nodeType === 3
  }

  /** 判断是否是元素节点 */
  isElementNode(node) {
    return node.nodeType === 1
  }

  /** 判断元素属性是否是指令 */
  isDirective(attrName) {
    // vue里面以v- 开头的都是指令
    return attrName.startsWith('v-')
  }
}
```

### 11. 验证一下
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>手写实现简单的vue渲染</title>
</head>
<body>
  <div id="app">
    <h1>模板表达式测试</h1>
    <h3>{{ msg }}</h3>
    <h3>{{ count }}</h3>
    <br />

    <h1>v-text测试</h1>
    <div v-text="msg"></div>
    <br />

    <h1>v-html测试</h1>
    <div v-html="testHtml"></div>
    <br />

    <h1>v-model测试</h1>
    <input type="text" v-model="msg">
    <input type="text" v-model="count">
    <br />

    <button @click="onClick">点击我</button>

  </div>
  <script src="./index.js" type="module"></script>
</body>
</html>
```