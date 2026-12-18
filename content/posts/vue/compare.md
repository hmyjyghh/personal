---
title: vue2.0 vs vue3.0
top: false
cover: false
toc: true
mathjax: true
date: 2021-11-29 18:43:23
password:
summary:
tags:
  - vue
categories:
---

## Vue 3.0

### 1. vue3.0 带来了什么

- 全新的构建工具 Vite
  - 全新的 web 开发构建工具
  - 本地开发时: 提供一个临时的本地服务器
  - 生产环境中: 使用 Rollup 进行项目的打包
  - vite 的构建速度比 webpack 快
- 组合式 API
  - 相同逻辑可以在不同组件中复用和组合
  - 同时兼容 options API
- 新的响应式机制 proxy
  - Vue2 中通过`Object.defineProperty` 来定义响应式数据
  - Vue3 中定义了全新的响应式机制-> `Proxy`
- 新的全家桶
  - VueRouter
  - Vuex
  - vue-cli
- 对 TypeScript 的全新支持
  - 使用 TypeScript 进行了重构
    - 为了防止应用增长，而产生的许多潜在的运行时静态类型错误

### 2. TypeScript

- 主要优势：
  - 静态类型检查
  - 环境声明
- 问题：
  - 增加了项目复杂度

### 3. setup() 使用

```js
const component = {
  setup() {
    const people = {
      name: '寒梦',
      age: 18,
    }

    const name = Vue.ref('')
    const getName = () => {
      name.value = people.name
    }

    const age = Vue.ref('')
    const getAge = () => {
      age.value = people.age
    }

    return {
      name,
      getName,
      age,
      getAge,
    }
  },
}
```

上述代码： 把相关联的代码 放在一起

- 更具可读性
- 更具可维护性

or

```js
const component = {
  setup() {
    const people = {
      name: '寒梦',
      age: 18,
    }

    return {
      ...userName(people),
      ...userAge(people),
    }
  },
}

const componentB = {
  setup() {
    const people = {
      name: '忘川',
      age: 16,
    }

    return {
      ...userName(people),
      ...userAge(people),
    }
  },
}

function userName(people) {
  const name = Vue.ref('')
  const getName = () => {
    name.value = people.name
  }

  return {
    name,
    getName,
  }
}

function userAge(people) {
  const age = Vue.ref('')
  const getAge = () => {
    age.value = people.age
  }

  return {
    age,
    getAge,
  }
}
```

上述代码： 把自己的模块 单独进行维护 可以很方便的复用

### 4. 组合式 API 解决的问题

- 更加良好的代码组织结构
- 相同的代码逻辑可以进行复用

### 5. setup() API

1. ref()
2. reactive()
3. isRef()
4. toRefs()
5. computed()
6. watch()
7. LifeCycle Hooks(新的生命周期)
8. Template refs
9. globalProperties
10. suspense

### 6. reactive 函数

reactive() 函数接收一个普通对象，返回一个响应式的数据对象, 想要使用创建的响应式数据也很简单，创建出来之后，在 setup 中 return 出去，直接在 template 中调用即可

```js
<template>
  {{ name }} // test
<template>

<script lang="ts">
import { defineComponent, reactive, ref, toRefs } from 'vue';
export default defineComponent({
  setup(props, context) {

    let state = reactive({
      name: 'test'
    });

    return state
  }
});
</script>
```

### 7. ref() 函数

ref() 函数用来根据给定的值创建一个响应式的数据对象，ref() 函数调用的返回值是一个对象，这个对象上只包含一个 value 属性, 只在 setup 函数内部访问 ref 函数需要加.value

```js
<template>
  <div class="mine">
    {{count}} // 10
  </div>
</template>

<script lang="ts">
import { defineComponent, ref } from 'vue';
export default defineComponent({
  setup() {
    const count = ref<number>(10)
    // 在js 中获取ref 中定义的值, 需要通过value属性
    console.log(count.value);
    return {
      count
    }
   }
});
</script>
```

- 在 reactive 对象中访问 ref 创建的响应式数据

```js
<template>
  <div class="mine">
    {{count}} - {{t}} // 10 -100
  </div>
</template>

<script lang="ts">
import { defineComponent, reactive, ref, toRefs } from 'vue';
export default defineComponent({
  setup() {
    const count = ref<number>(10)
    const obj = reactive({
      t: 100,
      count
    })
    // 通过reactive 来获取ref 的值时,不需要使用.value属性
    console.log(obj.count);
    return {
      ...toRefs(obj)
    }
   }
});
</script>
```

### 8. isRef() 函数

isRef() 用来判断某个值是否为 ref() 创建出来的对象

```js
<script lang="ts">
import { defineComponent, isRef, ref } from 'vue';
export default defineComponent({
  setup(props, context) {
    const name: string = 'vue'
    const age = ref<number>(18)
    console.log(isRef(age)); // true
    console.log(isRef(name)); // false

    return {
      age,
      name
    }
  }
});
</script>
```

### 9. toRefs() 函数

toRefs() 函数可以将 reactive() 创建出来的响应式对象，转换为普通的对象，只不过，这个对象上的每个属性节点，都是 ref() 类型的响应式数据

```js
<template>
  <div class="mine">
    {{name}} // test
    {{age}} // 18
  </div>
</template>

<script lang="ts">
import { defineComponent, reactive, ref, toRefs } from 'vue';
export default defineComponent({
  setup(props, context) {
    let state = reactive({
      name: 'test'
    });

    const age = ref(18)

    return {
      ...toRefs(state),
      age
    }
  }
});
</script>
```

### 10. computed()

该函数用来创造计算属性，和过去一样，它返回的值是一个 ref 对象。 里面可以传方法，或者一个对象，对象中包含 set()、get()方法

#### 1. 创建只读的计算属性

```js
import { computed, defineComponent, ref } from 'vue';
export default defineComponent({
  setup(props, context) {
    const age = ref(18)

    // 根据 age 的值，创建一个响应式的计算属性 readOnlyAge,它会根据依赖的 ref 自动计算并返回一个新的 ref
    const readOnlyAge = computed(() => age.value++) // 19

    return {
      age,
      readOnlyAge
    }
  }
});
</script>
```

#### 2. 通过 get()、set()方法创建一个可读可写的计算属性

```js
<script lang="ts">
import { computed, defineComponent, ref } from 'vue';
export default defineComponent({
  setup(props, context) {
    const age = ref<number>(18)

    const computedAge = computed({
      get: () => age.value + 1,
      set: value => age.value + value
    })
    // 为计算属性赋值的操作，会触发 set 函数, 触发 set 函数后，computedAge 的值会被更新
    age.value = 100
    return {
      age,
      computedAge
    }
  }
});
</script>
```

### 11. watch() 函数

watch 函数用来侦听特定的数据源，并在回调函数中执行副作用。默认情况是懒执行的，也就是说仅在侦听的源数据变更时才执行回调。

#### 1. 监听用 reactive 声明的数据源

```js
<script lang="ts">
import { computed, defineComponent, reactive, toRefs, watch } from 'vue';
interface Person {
  name: string,
  age: number
}
export default defineComponent({
  setup(props, context) {
    const state = reactive<Person>({ name: 'vue', age: 10 })

    watch(
      () => state.age,
      (age, preAge) => {
        console.log(age); // 100
        console.log(preAge); // 10
      }
    )
    // 修改age 时会触发watch 的回调, 打印变更前后的值
    state.age = 100
    return {
      ...toRefs(state)
    }
  }
});
</script>
```

#### 2. 监听用 ref 声明的数据源

```js
<script lang="ts">
import { defineComponent, ref, watch } from 'vue';
interface Person {
  name: string,
  age: number
}
export default defineComponent({
  setup(props, context) {
    const age = ref<number>(10);

    watch(age, () => console.log(age.value)); // 100

    // 修改age 时会触发watch 的回调, 打印变更后的值
    age.value = 100
    return {
      age
    }
  }
});
</script>
```

#### 3. 同时监听多个值

```js
<script lang="ts">
import { computed, defineComponent, reactive, toRefs, watch } from 'vue';
interface Person {
  name: string,
  age: number
}
export default defineComponent({
  setup(props, context) {
    const state = reactive<Person>({ name: 'vue', age: 10 })

    watch(
      [() => state.age, () => state.name],
      ([newName, newAge], [oldName, oldAge]) => {
        console.log(newName);
        console.log(newAge);

        console.log(oldName);
        console.log(oldAge);
      }
    )
    // 修改age 时会触发watch 的回调, 打印变更前后的值, 此时需要注意, 更改其中一个值, 都会执行watch的回调
    state.age = 100
    state.name = 'vue3'
    return {
      ...toRefs(state)
    }
  }
});
</script>
```

#### 4. stop 停止监听

在 setup() 函数内创建的 watch 监视，会在当前组件被销毁的时候自动停止。如果想要明确地停止某个监视，可以调用 watch() 函数的返回值即可，语法如下：

```js
<script lang="ts">
import { set } from 'lodash';
import { computed, defineComponent, reactive, toRefs, watch } from 'vue';
interface Person {
  name: string,
  age: number
}
export default defineComponent({
  setup(props, context) {
    const state = reactive<Person>({ name: 'vue', age: 10 })

    const stop =  watch(
      [() => state.age, () => state.name],
      ([newName, newAge], [oldName, oldAge]) => {
        console.log(newName);
        console.log(newAge);

        console.log(oldName);
        console.log(oldAge);
      }
    )
    // 修改age 时会触发watch 的回调, 打印变更前后的值, 此时需要注意, 更改其中一个值, 都会执行watch的回调
    state.age = 100
    state.name = 'vue3'

    setTimeout(()=> {
      stop()
      // 此时修改时, 不会触发watch 回调
      state.age = 1000
      state.name = 'vue3-'
    }, 1000) // 1秒之后取消watch的监听

    return {
      ...toRefs(state)
    }
  }
});
</script>
```

### 12. LifeCycle Hooks(新的生命周期)

新版的生命周期函数，可以按需导入到组件中，且只能在 setup() 函数中使用, 但是也可以在 setup 外定义, 在 setup 中使用

```js
<script lang="ts">
import { set } from 'lodash';
import { defineComponent, onBeforeMount, onBeforeUnmount, onBeforeUpdate, onErrorCaptured, onMounted, onUnmounted, onUpdated } from 'vue';
export default defineComponent({
  setup(props, context) {
    onBeforeMount(()=> {
      console.log('beformounted!')
    })
    onMounted(() => {
      console.log('mounted!')
    })

    onBeforeUpdate(()=> {
      console.log('beforupdated!')
    })
    onUpdated(() => {
      console.log('updated!')
    })

    onBeforeUnmount(()=> {
      console.log('beforunmounted!')
    })
    onUnmounted(() => {
      console.log('unmounted!')
    })

    onErrorCaptured(()=> {
      console.log('errorCaptured!')
    })

    return {}
  }
});
</script>
```

### 13. Template refs

通过 refs 来获取真实 dom 元素, 这个和 react 的用法一样,为了获得对模板内元素或组件实例的引用，我们可以像往常一样在 setup()中声明一个 ref 并返回它

1. 还是跟往常一样，在 html 中写入 ref 的名称
2. 在 stetup 中定义一个 ref
3. stetup 中返回 ref 的实例
4. onMounted 中可以得到 ref 的 RefImpl 的对象, 通过.value 获取真实 dom

```js
<template>
  <!--第一步：还是跟往常一样，在 html 中写入 ref 的名称-->
  <div class="mine" ref="elmRefs">
    <span>1111</span>
  </div>
</template>

<script lang="ts">
import { set } from 'lodash';
import { defineComponent, onMounted, ref } from 'vue';
export default defineComponent({
  setup(props, context) {
    // 获取真实dom
    const elmRefs = ref<null | HTMLElement>(null);
    onMounted (() => {
      console.log(elmRefs.value); // 得到一个 RefImpl 的对象, 通过 .value 访问到数据
    })

    return {
      elmRefs
    }
  }
});
</script>
```

### 14. Suspense 组件

> 异步组件

Vue3 提供 `Suspense` 组件，允许程序在等待异步组件时渲染兜底的内容，如 loading ，使用户体验更平滑。使用它，需在模板中声明，并包括两个命名插槽：`default` 和 `fallback`。Suspense 确保加载完异步内容时显示默认插槽，并将 `fallback` 插槽用作加载状态。

```vue
<template>
  <suspense>
    <template #default>
      <todo-list />
    </template>
    <template #fallback>
      <div>Loading...</div>
    </template>
  </suspense>
</template>
```

### 15. vue 3.x 完整组件模版结构

一个完整的 vue 3.x 完整组件模版结构包含了:组件名称、 props、components、setup(hooks、computed、watch、methods 等)

```vue
<template>
  <div class="mine" ref="elmRefs">
    <span>{{ name }}</span>
    <br />
    <span>{{ count }}</span>
    <div>
      <button @click="handleClick">测试按钮</button>
    </div>

    <ul>
      <li v-for="item in list" :key="item.id">{{ item.name }}</li>
    </ul>
  </div>
</template>
```

```js
<script lang="ts">
import { computed, defineComponent, getCurrentInstance, onMounted, PropType, reactive, ref, toRefs } from 'vue';

interface IState {
  count: 0,
  name: string,
  list: Array<object>
}

export default defineComponent({
  name: 'demo',
  // 父组件传子组件参数
  props: {
    name: {
      type: String as PropType<null | ''>,
      default: 'vue3.x'
    },
    list: {
      type: Array as PropType<object[]>,
      default: () => []
    }
  },
  components: {
    /// TODO 组件注册
  },
  emits: ["emits-name"], // 为了提示作用
  setup (props, context) {
    console.log(props.name)
    console.log(props.list)


    const state = reactive<IState>({
      name: 'vue 3.0 组件',
      count: 0,
      list: [
        {
          name: 'vue',
          id: 1
        },
        {
          name: 'vuex',
          id: 2
        }
      ]
    })

    const a = computed(() => state.name)

    onMounted(() => {

    })

    function handleClick () {
      state.count ++
      // 调用父组件的方法
      context.emit('emits-name', state.count)
    }

    return {
      ...toRefs(state),
      handleClick
    }
  }
});
</script>
```

## Vue 2.0

### 1. options API 的局限性

无法将`相同逻辑`在`不同组件`中进行`复用`和`组合`

### 2. Vue2 组件的局限性

- 组件越大, 可读性越差
- 相同的代码逻辑很难在多个组件中复用

## Vue2 与 Vue3 的对比

- 新增了 Composition API
- 更方便的支持了 jsx
- Vue 3 的 Template 支持多个根标签
- 对虚拟 DOM 进行了重写、对模板的编译进行了优化操作
- 大量的 API 挂载在 Vue 对象的原型上，难以实现 TreeShaking。


**简洁版区别**
- 组合式API
- 生命周期的变化
- 多根节点
- 响应式原理 Proxy
- 虚拟DOM 增加`patchFlag`
- Diff 优化
- 打包优化 有利于 `tree-shaking`
- TypeScript 支持
- 事件缓存
- 异步组件
- Teleport


`组合式API`除了增强了代码的可读性、内聚性，组合式API 还提供了较为完美的逻辑复用性方案



## 参考资料
- [快速掌握vue3](https://zhuanlan.zhihu.com/p/268705817?utm_source=wechat_session&utm_medium=social&utm_oi=645918469934288896)
- [梳理 Vue3 相比于 Vue2](https://mp.weixin.qq.com/s/PdG6YYi4_QkUXA0PC_I5JQ)




