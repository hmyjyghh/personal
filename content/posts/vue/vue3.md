## @vue/compiler-core

### 0. vue3 性能提升体现在哪些方面

1. 代码层面，全新的响应式系统，Proxy ===>>>  Object.defineProperty， 响应式系统优化
2. 编译层面，静态提升、动态标记、事件缓存 (有效跳过大量diff 过程)
3. 打包时，更好的支持tree-shaking, 因此整体体积更小，加载更快

- 静态提升

  - 纯文本节点、静态 HTML 标签，将这些静态节点提取出来，只在首次渲染时创建，后续渲染时直接复用，避免了重复创建这些节点带来的性能开销。
```vue
// 静态提升
<template>
  <div>
    <!-- 静态文本节点会被提升 -->
    <p>这是一段静态文本</p>
    <p>{{ dynamicValue }}</p>
  </div>
</template>
```

- Patch Flag
  - 为动态节点添加标记。
  - 在虚拟 DOM 对比过程中，Vue 3 可以根据这些标记快速定位到需要更新的节点，只对有标记的动态节点进行比较和更新，而跳过那些静态节点，大大提高了虚拟 DOM 的更新效率。


- 事件缓存
  - 对于绑定在模板中的事件处理函数，Vue 3 会对其进行缓存。
  - 这样在每次渲染时，如果事件处理函数没有发生变化，就不会重新创建新的函数实例，减少了内存开销和垃圾回收的压力。


3. 打包优化

  - 组合式 API 是 Vue 3 的一大特性，它也高度支持 Tree - shaking。
  - 当你使用组合式 API 中的函数（如 reactive、ref、computed 等）时，只有被实际使用的函数才会被打包。

### 1. 哪些是 vue2.x 的性能提升点？

  - `diff` 如果你想到了 `diff`，那怎么更快？
  - `proxy` 当然比 `Object.defineProperty` 好，为啥？按需？
  - `SSR` 更多的利用静态字符串拼接
  - ...

### 2. 纯静态

```js
<div>
  <h1>hello world!</h1>
</div>
```

### 3. 动静结合

```js
<div>
  <h1>hello world!</h1>
  <p>{{ text }}</p>
</div>
```

业务中绝大部分情况都是动静结合的，所以在处理这种类型的页面上做优化，可以获取到最大的收益

### 4. 分治思想

> 分而治之，将大的，复杂的问题拆解成若干类似的小问题

### 5. 分！

```js
// 1. 先怎么分？是不是把静态的和动态的要先分开？怎么体现？

// 2. 存在哪儿？

// 3. 还可以继续分吗？怎么甄别呢？
```

![patchFlag](/assets/images/vue/patchFlag.png)

----位运算
```js
export const enum PatchFlags {
  TEXT = 1,// 动态的文本节点
  CLASS = 1 << 1,  // 2 动态的 class
  STYLE = 1 << 2,  // 4 动态的 style
  PROPS = 1 << 3,  // 8 动态属性，不包括类名和样式
  FULL_PROPS = 1 << 4,  // 16 动态 key，当 key 变化时需要完整的 diff 算法做比较
  HYDRATE_EVENTS = 1 << 5,  // 32 表示带有事件监听器的节点
  STABLE_FRAGMENT = 1 << 6,   // 64 一个不会改变子节点顺序的 Fragment
  KEYED_FRAGMENT = 1 << 7, // 128 带有 key 属性的 Fragment
  UNKEYED_FRAGMENT = 1 << 8, // 256 子节点没有 key 的 Fragment
  NEED_PATCH = 1 << 9,   // 512
  DYNAMIC_SLOTS = 1 << 10,  // 动态 solt
  HOISTED = -1,  // 特殊标志是负整数表示永远不会用作 diff
  BAIL = -2 // 一个特殊的标志，指代差异算法
}
```

vue3 靶向更新 patchFlag


```js
// like fiber!
// Block - Block Tree
{
  tag: 'div',
  children: [
    { tag: 'h1', children: 'hello world!' },
    { tag: 'p', children: ctx.text, patchFlag: 1 /* TEXT */ },
  ],
  dynamicChildren: [
    // 所有子元素中动态的部分哦
    { tag: 'p', children: ctx.text, patchFlag: 1 /* TEXT */ },
  ]
}
```

### 6. 反模式一下，怎么给上面的思路造成难题？

```js
// demo1
<div>
  <h1>hello world!</h1>
  <div v-if="someCondition">
    <p>{{ text }}</p>
  </div>
  <section v-else>
    <p>{{ text }}</p>
  </section>
</div>

// demo2
<div>
  <p v-for="i in list">{{ i }}</p>
</div>
```

### 7. 导致问题的原因找到了吗？如何解决？

```js
// 尽量保持一样的结构
{
  tag: 'div',
  children: [
    { tag: 'h1', children: 'hello world!' },
    // ...
  ],
  dynamicChildren: [
    // v-if 也作为一个 Block
    // 现在，我们有了 Block Tree!
    { tag: 'div', dynamicChildren: []},
    { tag: 'section', dynamicChildren: []},
  ]
}
```

### 8. 并不能彻底解决可能的边界情况，怎么兜底？

> 分治的好处，随时可以退一步海阔天空

```js
<p v-for='i in 100'>{{ i }}</p>
<p v-for='i in list'>{{ i }}</p>
```

### 9. 新的数据结构一定对应着新的渲染函数

[playground](https://sfc.vuejs.org/#eyJBcHAudnVlIjoiPHRlbXBsYXRlPlxuICA8aDE+e3sgbXNnIH19PC9oMT5cbjwvdGVtcGxhdGU+XG5cbjxzY3JpcHQgc2V0dXA+XG5jb25zdCBtc2cgPSAnSGVsbG8gV29ybGQhJ1xuPC9zY3JpcHQ+In0=)

```js
// 感受一下

// openBlock
// disableTracking ？？？？
function openBlock(disableTracking = false) {
  blockStack.push((currentBlock = disableTracking ? null : []));
}

function createBlock(type, props, children, patchFlag, dynamicProps) {
  const vnode = createVNode(type, props, children, patchFlag, dynamicProps, true);
  // 构造 `Block Tree`
  vnode.dynamicChildren = currentBlock || EMPTY_ARR;
  closeBlock();
  // 注意是需要条件的
  if (someCondition === true) {
      currentBlock.push(vnode);
  }
  return vnode;
}

// 不是所有的都可以是 Block 的
if (
  isBlockTreeEnabled > 0 &&
  // avoid a block node from tracking itself
  !isBlockNode &&
  // has current parent block
  currentBlock &&
  // presence of a patch flag indicates this node needs patching on updates.
  // component nodes also should always be patched, because even if the
  // component doesn't need to update, it needs to persist the instance on to
  // the next vnode so that it can be properly unmounted later.
  (patchFlag > 0 || shapeFlag & ShapeFlags.COMPONENT) &&
  // the EVENTS flag is only for hydration and if it is the only flag, the
  // vnode should not be considered dynamic due to handler caching.
  patchFlag !== PatchFlags.HYDRATE_EVENTS
) {
  currentBlock.push(vnode)
}
```

现在可以这么写渲染函数了

```js
<div>
  <h1>hello world!</h1>
</div>

const render = ()
  => (openBlock(), createBlock('div', null, [createVNode('h1', null, 'hello world!')]))
```

### 10. 上面的渲染函数可以优化吗？

```js
// hoists
let __h1__ = createVNode('h1', null, 'hello world!')

const render = ()
  => (openBlock(), createBlock('div', null, [__h1__]))
```

### 11. 节点提升的有效范围？

> 可以理解为，### 哪些是不可以被提升的

 - 动态 props
 - ref
 - 自定义指令
 - ...

### 12. 节点不能提升了，我们就眼巴巴望着？

```js
<div>
  <h1 class='foo'>{{ text }}</h1>
</div>

// props hoists
let __cls__ = { class: 'foo' }
const render = () => (openBlock(), createBlock('div', null, [
  createVNode('p', __cls__, ctx.text, PatchFlags.TEXT)
]))
```

### 13. 还可以继续？

```js
// 预先字符串化！！！
export function createStaticVNode(
  content: string,
  numberOfNodes: number
): VNode {
  // A static vnode can contain multiple stringified elements, and the number
  // of elements is necessary for hydration.
  const vnode = createVNode(Static, null, content)
  vnode.staticCount = numberOfNodes
  return vnode
}

// 当然是满足一定量的情况，比如超过 20 个满足条件的节点，才能被预先字符串化

```

### 14. 还有啥可以优化的？

> 还知道 React 的一个坑点吗？

```js
import React from 'react'
import A from './components/A'

function App() {

  return (
    <>
      <A onClick={() => handleSomeClick()} />
    </>
  )
}
```

```js
const handler = () => handleSomeClick()
(openBlock(), createBlock(A, { onClick: handler }))

// v-once
```

此外还有很多优化和值得### 的地方，比如代码层面

### 15. 为啥多了那么多个 compile-* 的文件夹？


---


看代码，编译原理

[the super tiny compiler](https://github.com/jamiebuilds/the-super-tiny-compiler/blob/master/the-super-tiny-compiler.js)

[看这儿](https://github.com/jamiebuilds/the-super-tiny-compiler)

推荐一个正则[可视化工具](https://jex.im/regulex/#!flags=&re=%5E(a%7Cb)*%3F%24)

还有 [vue3 template explorer](https://vue-next-template-explorer.netlify.app/#%7B%22src%22%3A%22%3Cdiv%3EHello%20World!%3C%2Fdiv%3E%22%2C%22options%22%3A%7B%22mode%22%3A%22module%22%2C%22filename%22%3A%22Foo.vue%22%2C%22prefixIdentifiers%22%3Afalse%2C%22hoistStatic%22%3Afalse%2C%22cacheHandlers%22%3Afalse%2C%22scopeId%22%3Anull%2C%22inline%22%3Afalse%2C%22ssrCssVars%22%3A%22%7B%20color%20%7D%22%2C%22compatConfig%22%3A%7B%22MODE%22%3A3%7D%2C%22whitespace%22%3A%22condense%22%2C%22bindingMetadata%22%3A%7B%22TestComponent%22%3A%22setup-const%22%2C%22setupRef%22%3A%22setup-ref%22%2C%22setupConst%22%3A%22setup-const%22%2C%22setupLet%22%3A%22setup-let%22%2C%22setupMaybeRef%22%3A%22setup-maybe-ref%22%2C%22setupProp%22%3A%22props%22%2C%22vMySetupDir%22%3A%22setup-const%22%7D%7D%7D)

