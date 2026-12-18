---
title: vue基础篇，常用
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

## 一、vue生命周期

### 1. 生命周期钩子函数

* beforeCreate
  * 在实例初始化之后,进行数据侦听和事件/侦听器的配置之前同步调用。
* created
  * 在实例创建完成后被立即同步调用。在这一步中，实例已完成对选项的处理，意味着以下内容已被配置完毕：数据侦听、计算属性、方法、事件/侦听器的回调函数。然而，挂载阶段还没开始，且 $el property 目前尚不可用。
* beforeMount
  * 在挂载开始之前被调用：相关的 `render` 函数首次被调用。
* mounted
  * dom实例挂载完成。
* beforeUpdate
  * 在数据发生改变后，DOM 被更新之前被调用。这里适合在现有 DOM 将要被更新之前访问它，比如移除手动添加的事件监听器。
* updated
  * 在数据更改导致的虚拟 DOM 重新渲染和更新完毕之后被调用。
* beforeDestroy
  * 实例销毁之前调用。在这一步，实例仍然完全可用。
* destroyed
  * 实例销毁后调用。该钩子被调用后，对应 Vue 实例的所有指令都被解绑，所有的事件监听器被移除，所有的子实例也都被销毁。

### 2. 生命周期钩子函数图表解析
vue2.0|description
-|:-:
beforeCreate|组件实例刚被创建，组件属性计算之前，如data属性等，this.data、this.$el都是undefined
created|组件实例创建完成，属性已绑定，但dom未生成，$el属性不存在undefined，this.data有值
beforeMount|模板编译/挂载之前，data、$el都有值，dom树显示的是，虚拟dom
mounted|模板编译/挂载之后，data、$el都有值，dom树显示正常节点
beforeUpdated|组件更新之前
updated|组件更新之后
activated|for keep-alive，组件被激活时使用
deactivated|for keep-alive，组件被移除时调用
beforeDestory|组件销毁前调用
destoryed|组件销毁后调用

### 3. 生命周期图示

![lifecycle](/assets/images/lifecycle.png)

## 二、组件通信
1. 组件通信的几种方式

* props 
* $emit
* eventbus
* vuex
* $refs
* provide/inject
* $parent/$children
* $attrs/$listeners
* localStorage/sessionStorage

2. 常见使用场景
- 父子通信： 父向子传递数据是通过 props，子向父是通过 events（ $emit）；通过父链 / 子链也可以通信（ $parent / $children）；ref 也可以访问组件实例；provide / inject API； $attrs/listeners
- 兄弟通信： eventbus；Vuex
- 跨级通信： eventbus；Vuex；provide / inject ； $attrs/listeners

## 三、插槽
1. 匿名插槽, 又叫默认插槽

2. 具名插槽

3. 作用域插槽

```vue
<template>
  <div class="father">
    <h3>这里是父组件</h3>
    <child>
      <template slot-scope="user">
        <div class="tmpl">
          <span v-for="item in user.data">{{item}}</span>
        </div>
      </template>
    </child>
</template>
```

```vue
<template>
  <div class="child">
    <h3>这里是子组件</h3>
    // 作用域插槽
    <slot :data="data"></slot>
  </div>
</template>

<script>
export default {
  data: function(){
    return {
      data: ['zhangsan','lisi','wanwu','zhaoliu','tianqi','xiaoba']
    }
  }
}
</script>
```

![slot](/assets/images/slot.png)

4. 插槽的实现原理

- 内容分发
- 占位符

## 四、watch 和 computed

1. 侦听属性watch

2. 缓存属性computed

* computed和watch的区别是什么？

### 计算属性computed
1. 支持缓存，只有依赖数据发生改变，才会重新进行计算
2. 不支持异步，当computed内有异步操作时无效，无法监听数据的变化
3. computed 属性值会默认走缓存，计算属性是基于它们的响应式依赖进行缓存的，也就是基于data中声明过或者父组件传递的props中的数据通过计算得到的值
4. 如果一个属性是由其他属性计算而来的，这个属性依赖其他属性，是一个多对一或者一对一，一般用computed
5. 如果computed属性属性值是函数，那么默认会走get方法；函数的返回值就是属性的属性值；在computed中的，属性都有一个get和一个set方法，当数据变化时，调用set方法。

### 侦听属性watch
1. 不支持缓存，数据改变，直接会触发相应的操作；
2. watch支持异步；
3. 监听的函数接收两个参数，第一个参数是最新的值；第二个参数是输入之前的值；
4. 当一个属性发生变化时，需要执行对应的操作；一对多；
5. 监听数据必须是data中声明过或者父组件传递过来的props中的数据，当数据变化时，触发其他操作，函数有两个参数，
  - immediate：组件加载立即触发回调函数执行，
  - deep: 深度监听，为了发现对象内部值的变化，复杂类型的数据时使用，例如数组中的对象内容的改变，注意监听数组的变动不需要这么做。
  
  **注意：deep无法监听到数组的变动和对象的新增，参考vue数组变异,只有以响应式的方式触发才会被监听到。**

![computed](/assets/images/computed.png)

## 五、nextTick

在下次 DOM 更新循环结束之后执行延迟回调。在修改数据之后立即使用这个方法，获取更新后的 DOM。

## 六、vuex 状态管理

### 概念

Vuex 是一个专为 Vue.js 应用程序开发的*状态管理模式*。

它采用集中式存储管理应用的所有组件的状态，并以相应的规则保证状态以一种可预测的方式发生变化。

###  vuex五大件
 
* state

数据的存放地

* actions

Action 类似于 mutation，不同在于：

  Action 提交的是 mutation，而不是直接变更状态。
  Action 可以包含任意异步操作。
* mutations
  * Mutation 必须是同步函数
  * 更改 Vuex 的 store 中的状态的唯一方法是提交 mutation。

```js
mutations: {
  increment (state, n) {
    state.count += n
  }
}

store.commit('increment', 10)
```

* module

由于使用单一状态树，应用的所有状态会集中到一个比较大的对象。当应用变得非常复杂时，store 对象就有可能变得相当臃肿。

为了解决以上问题，Vuex 允许我们将 store 分割成模块（module）。每个模块拥有自己的 state、mutation、action、getter、甚至是嵌套子模块——从上至下进行同样方式的分割：


```js
import CityModule from 'CityModule.js'

export default new Vuex.Store({
  modules: {
    CityModule
  }
});

// CityModule.js 
// 每个module 也是有自己的 state mutations actions 等

const module = {
  namespaced: true, // 使其成为带命名空间的模块。
  state: {
    name: "hhh"
  },
  mutations: {
    getName() {
      console.log("aaaa");
    }
  },
  actions: {
    getUserData() {

    }
  },
  getters: {}
}

export default module
```

* getters（派生状态）

###  vuex辅助函数

* mapState
* mapActions
* mapMutations

```js
import { mapState, mapMutations, mapActions } from 'vuex'

computed: {
  ...mapState("CityModule", ["name"]) // 这里混入的是模块里面的
}

methods: {
  ...mapMutations("CityModule", ["getName"]),
  ...mapActions("CityModule", ["getUserData"])
}

// 混入的是 store/index.js state 里面的
computed: {
  ...mapState({
    menuIsCollapse: state => state.menuIsCollapse,
    openedTabs: state => state.openedTabs,
    openedSelTabs: state => state.openedSelTabs,
    isSpread: state => state.isSpread
  }),
},

methods: {
  ...mapMutations({
    UPDATE_OPENED_TABS: 'UPDATE_OPENED_TABS',
    UPDATE_OPENED_SELTABS: 'UPDATE_OPENED_SELTABS'
  })
}
```

将state对象里面的属性混入到计算属性中, 将mutations,actions中的方法混入到methods 中, 可以用this 直接访问

### 理想的状态管理工具需要解决的问题

1. 状态更新的设计，`API` 足够少，且简单
2. 如何共享状态
3. 状态提升
4. 状态下降
5. 同步、异步的处理
6.  持久状态和临时状态如何区分维护
7.  状态更新的事务如何管理
8. 去中心化
9. ...


### mutation和action有什么区别 ?

- 更改Vuex 的store 中的状态的唯一办法就是提交`mutation`

  - dispatch

### 怎么监听vuex 数据的变化

watch, watchEffect(vue3)

- 另外vuex 也提供了订阅的API: `store.subscribe`

```js
// 在 Vuex 插件中监听数据变化
const myPlugin = (store) => {
  store.subscribe((mutation, state) => {
    console.log(`触发了 ${mutation.type} mutation，新的 state 是`, state);
    // 可以在这里添加其他逻辑
  });
};

const store = new Vuex.Store({
  state: {
    count: 0
  },
  mutations: {
    increment(state) {
      state.count++;
    }
  },
  plugins: [myPlugin]
});

// Vuex 插件是一个函数，它接收 store 作为参数。你可以在插件中监听 store 的 subscribe 方法，该方法会在每次 mutation 被调用后触发。
```


## vuex 核心原理分析

[源代码地址](https://github.com/vuejs/vuex/tree/dev/src)

我们不直接硬生生的去分析源码，现在希望大家抛掉对 `vuex` 的所有记忆，让我们回到几年前`vuex`诞生的那个时间点，从头开始去思考基于 `FLUX` 思想，如何打造一个我们自己的状态管理工具


### a. 站在`FLUX` 的角度去思考

在开发中面临最多的场景是状态重复但是不集中

```vue
// a.vue
<h1>{{ username }}</h1>

// b.vue
<h2>
  {{ username }}
</h2>

/**
* 如果 username 需要在每个组件都获取一次，是不是很麻烦，虽然可以通过共同的父级传入，但是不都是这种理想情况
*/
```

这里其实就出现了状态重复的问题，在不同的组件中依赖了同样的状态，重复就会导致不对等的风险，基于 `FLUX` 的思想，我们设计的状态管理将是中心化的工具，也就是集中式存储管理应用的所有组件的状态，大白话，就是将所有的状态放在一个全局的 `Tree` 结构中，集中放在一起的好处是可以有效避免重复的问题，也更好的管理，将状态和视图层解耦


### b. 如何去更改状态

自由即代表了混乱，`FLUX` 推崇以一种可预测的方式发生变化，而且有且唯一一种，这样的好处是所有的行为可预测，可测试，对于之后做个` dev-tool` 去调试、时间旅行都很方便，现在的问题就是要去思考同步和异步的问题了，为了区分的更清楚，我们定义两种行为，`Actions` 用来处理异步状态变更（内部还是调用 `Mutations`），`Mutations` 处理同步的状态变更，整个链路应该是一个闭环，单向的，完美契合 `FLUX` 的思想

「页面 dispatch/commit」-> 「actions/mutations」-> 「状态变更」-> 「页面更新」-> 「页面 dispatch/commit」...



现在，可以借用这个图了

![vuex](https://i1.wp.com/user-gold-cdn.xitu.io/2020/4/2/171396e1d42df794?w=701&h=551&f=png&s=30808)

### c. 如何和 `vue` 集成呢？

插件呀～这样可以和 `vue` 集成在一起，通过 `mixin` 将 `$store` 这样的快速访问 `store` 的快捷属性注入到每一个 `vue` 实例中

> [开发 vue 插件](https://cn.vuejs.org/v2/guide/plugins.html)



### d. 怎么让 `store` 是响应式的呢？

利用 `vue` `data` 里的状态是响应式的啊～



### e. 代码实现

Step1 - store 注册

```js
/**
* store.js - store 注册
*/
let Vue

// vue 插件必须要这个 install 函数
export function install(_Vue) {
  // 拿到 Vue 的构造器，存起来
  Vue = _Vue
  // 通过 mixin 注入到每一个vue实例 👉 https://cn.vuejs.org/v2/guide/mixins.html
  Vue.mixin({ beforeCreate: vuexInit })
  
  function vuexInit () {
    const options = this.$options
    // 这样就可以通过 this.$store 访问到 Vuex 实例，拿到 store 了
    if (options.store) {
      this.$store = typeof options.store === 'function'
        ? options.store()
        : options.store
    } else if (options.parent && options.parent.$store) {
      this.$store = options.parent.$store
    }
  }
}
```



Step2 - 响应式

```js
/**
* store.js - 实现响应式
*/
export class Store {
  constructor(options = {}) {
    resetStoreVM(this, options.state)
  }
  
  get state () {
    return this._vm._data.$$state
  }
}

function resetStoreVM(store, state) {
  // 因为 vue 实例的 data 是响应式的，正好利用这一点，就可以实现 state 的响应式
  store._vm = new Vue({
    data: {
      $$state: state
    }
  })
}
```



Step3 - 衍生数据

```js
/**
* store.js - 衍生数据（getters）
*/
export class Store {
  constructor(options = {}) {
    
    const state = options.state
    
    resetStoreVM(this, state)
    
    // 我们用 getters 来收集衍生数据 computed
    this.getters = {}
    
    // 简单处理一下，衍生不就是计算一下嘛，传人 state
    _.forEach(this.getters, (name, getterFn) => {
      Object.defineProperty(this.getters, name, {
        get: () => getterFn(this.state)
      })
    })
  }
  
  get state () {
    return this._vm._data.$$state
  }
}

function resetStoreVM(store, state) {
  store._vm = new Vue({
    data: {
      $$state: state
    }
  })
}
```



Step4 - Actions/Mutations

```js
/**
* store.js - Actions/Mutations 行为改变数据
*/
export class Store {
  constructor(options = {}) {
    
    const state = options.state
    
    resetStoreVM(this, state)
    
    this.getters = {}
    
    _.forEach(options.getters, (name, getterFn) => {
      Object.defineProperty(this.getters, name, {
        get: () => getterFn(this.state)
      })
    })
    
    // 定义的行为，分别对应异步和同步行为处理
    this.actions = {}
    this.mutations = {}
    
    _.forEach(options.mutations, (name, mutation) => {
      this.mutations[name] = payload => {
        // 最终执行的就是 this._vm_data.$$state.xxx = xxx 这种操作
        mutation(this.state, payload)
      }
    })
    
    _.forEach(options.actions, (name, action) => {
      this.actions[name] = payload => {
        // action 专注于处理异步，这里传入 this，这样就可以在异步里面通过 commit 触发 mutation 同步数据变化了
        action(this, payload)
      }
    })
  }
  
  // 触发 mutation 的方式固定是 commit
  commit(type, payload) {
    this.mutations[type](payload)
  }
  
  // 触发 action 的方式固定是 dispatch
  dispatch(type, payload) {
    this.actions[type](payload)
  }
  
  get state () {
    return this._vm._data.$$state
  }
}

function resetStoreVM(store, state) {
  store._vm = new Vue({
    data: {
      $$state: state
    }
  })
}
```



Step5 - 分形，拆分出多个 Module

```js
// module 可以对状态模型进行分层，每个 module 又含有自己的 state、getters、actions 等

// 定义一个 module 基类
class Module {
	constructor(rawModule) {
    this.state = rawModule || {}
    this._rawModule = rawModule
    this._children = {}
  }
  
  getChild (key) {
    return this._children[key]
  }
  
   addChild (key, module) {
    this._children[key] = module
  }
}

// module-collection.js 把 module 收集起来
class ModuleCollection {
  constructor(options = {}) {
    this.register([], options)
  }
  
  register(path, rawModule) {
    const newModule = new Module(rawModule)
    if (path.length === 0 ) {
      // 如果是根模块 将这个模块挂在到根实例上
      this.root = newModule
    }
    else {
      const parent = path.slice(0, -1).reduce((module, key) => {
        return module.getChild(key)
      }, this.root)
      
      parent.addChild(path[path.length - 1], newModule)
    }
    
    // 如果有 modules，开始递归注册一波
    if (rawModule.modules) {
      _.forEach(rawModule.modules, (key, rawChildModule) => {
        this.register(path.concat(key), rawChildModule)
      })
    }
  }
}

// store.js 中
export class Store {
  constructor(options = {}) {
    // 其余代码...
    
    // 所有的 modules 注册进来
    this._modules = new ModuleCollection(options)
    
    // 但是这些 modules 中的 actions, mutations, getters 都没有注册，所以我们原来的方法要重新写一下
    // 递归的去注册一下就行了，这里抽离一个方法出来实现
    installModule(this, this.state, [], this._modules.root);
  }
}

function installModule(store, state, path, root) {
  // getters
  const getters = root._rawModule.getters
  if (getters) {
    _.forEach(getters, (name, getterFn) => {
      Object.defineProperty(store.getters, name, {
        get: () => getterFn(root.state)
      })
    })
  }
  
  // mutations
  const mutations = root._rawModule.mutations
  if (mutations) {
    _.forEach(mutations, (name, mutation) => {
      let _mutations = store.mutations[name] || (store.mutations[name] = [])
      _mutations.push(payload => {
        mutation(root.state, payload)
      })
      
      store.mutations[name] = _mutations
    })
  }
  
  // actions
  const actions = root._rawModule.actions
  if (actions) {
    _.forEach(actions, (name, action) => {
      let _actions = store.actions[name] || (store.actions[name] = [])
      _actions.push(payload => {
        action(store, payload)
      })
      
      store.actions[name] = _actions
    })
  }
  
  // 递归
  _.forEach(root._children, (name, childModule) => {
    installModule(this, this.state, path.concat(name), childModule)
  })
}
```



Step6 - 插件机制

```js
(options.plugins || []).forEach(plugin => plugin(this))
```



以上只是以最简化的代码实现了 `vuex` 核心的 `state` `module` `actions` `mutations` `getters` 机制

可参考：

[若川的文章](https://juejin.cn/post/6844904001192853511#heading-12)


### 状态管理 常见面试题

1. 是否了解vuex? 原理层面？
2. 是否了解FLUX? `FLUX` 的思想是什么？
3. vuex怎么实现异步的？
4. vuex辅助函数怎么实现的？
5. vuex怎么实现响应式的？


## 七、vue-router
路由管理

### 1. 包含的功能
* 嵌套的路由/视图表
* 模块化的、基于组件的路由配置
* 路由参数、查询、通配符
* 基于 Vue.js 过渡系统的视图过渡效果
* 细粒度的导航控制
* 带有自动激活的 CSS class 的链接
* HTML5 历史模式或 hash 模式，在 IE9 中自动降级
* 自定义的滚动条行为

### 2. routerֵ使用

#### 动态路由匹配
#### 响应路由参数变化
#### 捕获所有路由或者404路由
#### 嵌套路由
#### 编程式导航
```js
router.push 
router.replace 
router.go
```
#### 命名路由

#### 导航守卫

完整的导航解析流程

* 导航被触发
* 在失活的组件里调用离开守卫
* 调用全局的beforeEach守卫
* 在重用的组件里调用beforeRouterUpdate守卫(2.2+)
* 在路由配置里调用beforeEnter
* 解析异步路由组件
* 在被激活的组件里调用beforeRouterEnter
* 调用全局的beforeResolve守卫(2.5+)
* 导航被确认
* 调用全局的afterEach钩子
* 触发DOM更新
* 用创建好的实例调用beforeRouterEnter守卫中传给next的回调函数

#### 面试题：
1. pushState 时，会触发 popstate 吗？

1. 没有#
2. pushState/replaceState 并不会触发 popstate 事件，这时我们需要手动触发页面的重新渲染。
3. 我们可以使用 popstate 来监听 url 的变化
4. popstate 到底什么时候才能触发？

  4.1 点击浏览器后退按钮

  4.2 点击浏览器前进按钮

  4.3 js 调用 back 方法

  4.4 js 调用 forward 方法
  
  4.5 js 调用 go 方法


### 2. 前端路由特性
1. 根据不同的 url 渲染不同内容 
2. 不刷新⻚⾯

**也就是可以在改变 url 的前提下，保证⻚⾯不刷新。**


### 3. Hash 原理及实现
1. url 中的 hash 值只是客⼾端/浏览器端的⼀种状态，向服务器发送请求的时候，hash 部分的值不会携带。 
2. hash 值的更改，并不会导致⻚⾯的刷新
3. hash 值的更改，会在浏览器的访问历史中增加记录，所以我们可以通过浏览器的回退、前进按钮 控制 hash 的切换 
4. hash 值的更改，会触发 hashchange 事件


### 4. History 原理及实现

h5中2个重要的API: `pushState`和`replaceState`

这两个 api 都可以在不刷新⻚⾯的情况下，操作浏览器历史记录。 

不同的是，pushState 会增加历史记录，replaceState 会直接替换当前历史记录。 

History Api 有以下⼏种特性： 

1. history.pushState() 或 history.replaceState() 不会触发 popstate 事件，这时我们需要⼿动触发⻚⾯渲染； 
2. 可以使⽤ popstate 事件来监听 url 的变化 
3. 只有⽤⼾点击浏览器倒退按钮和前进按钮，或者使⽤ JavaScript 调⽤ back、forward、go ⽅法时 才会触发 popstate。


他们的参数是⼀样的，三个参数分别是： 
1. state:⼀个与指定⽹址相关的状态对象，popstate 事件触发时，该对象会传⼊回调函数。如果不需 要这个对象，此处可以填 null。 
2. title：新⻚⾯的标题，但是所有浏览器⽬前都忽略这个值，因此这⾥可以填 null。 
3. url：新的⽹址，必须与当前⻚⾯处在同⼀个域。浏览器的地址栏将显⽰这个⽹址。

## 八、自定义指令

### 1. 注册全局指令

注册或获取全局指令。

* Vue.directive(id, [definition])

* 参数
  * {string} id
  * {Function | Object} [definition]

```js
// 注册
Vue.directive('my-directive', {
  bind: function () {},
  inserted: function () {},
  update: function () {},
  componentUpdated: function () {},
  unbind: function () {}
})

// 注册 (指令函数)
Vue.directive('my-directive', function () {
  // 这里将会被 `bind` 和 `update` 调用
})

// getter，返回已注册的指令
var myDirective = Vue.directive('my-directive')
```

### 2. 注册局部指令

* 1. 组件中接受一个 directives 的选项：
```js
directives: {
  focus: {
    // 指令的定义
    inserted: function (el) {
      el.focus()
    }
  }
}
```

* 2. 使用: 可以在模板中任何元素上使用新的 v-focus property

```js
<input v-focus>
```

### 3. 钩子函数

一个指令定义对象可以提供如下几个钩子函数 (均为可选)：

- `bind`：只调用一次，指令第一次绑定到元素时调用。在这里可以进行一次性的初始化设置。

- `inserted`：被绑定元素插入父节点时调用 (仅保证父节点存在，但不一定已被插入文档中)。

- `update`：所在组件的 VNode 更新时调用，但是可能发生在其子 VNode 更新之前。指令的值可能发生了改变，也可能没有。但是你可以通过比较更新前后的值来忽略不必要的模板更新 (详细的钩子函数参数见下)。

- `componentUpdated`：指令所在组件的 VNode 及其子 VNode 全部更新后调用。

- `unbind`：只调用一次，指令与元素解绑时调用。

### 4. 钩子参数

指令钩子函数会被传入以下参数：

* el：指令所绑定的元素，可以用来直接操作 DOM。
* binding：一个对象，包含以下 property：
  * name：指令名，不包括 v- 前缀。
  * value：指令的绑定值，例如：v-my-directive="1 + 1" 中，绑定值为 2。
  * oldValue：指令绑定的前一个值，仅在 update 和 componentUpdated 钩子中可用。无论值是否改变都可用。
  * expression：字符串形式的指令表达式。例如 v-my-directive="1 + 1" 中，表达式为 "1 + 1"。
  * arg：传给指令的参数，可选。例如 v-my-directive:foo 中，参数为 "foo"。
  * modifiers：一个包含修饰符的对象。例如：v-my-directive.foo.bar 中，修饰符对象为 { foo: true, bar: true }。
* vnode：Vue 编译生成的虚拟节点。移步 VNode API 来了解更多详情。
* oldVnode：上一个虚拟节点，仅在 update 和 componentUpdated 钩子中可用。

### 5. 函数简写
当 `bind` 和 `update` 钩子函数存在相同的逻辑时, 可以简写
```js
Vue.directive('color-swatch', function (el, binding) {
  el.style.backgroundColor = binding.value
})
```

### 6. 对象字面量

如果指令需要多个值，可以传入一个 `JavaScript 对象字面量`。记住，指令函数能够接受所有合法的 JavaScript 表达式。

```html
<div v-demo="{ color: 'white', text: 'hello!' }"></div>
```

```js
Vue.directive('demo', function (el, binding) {
  console.log(binding.value.color) // => "white"
  console.log(binding.value.text)  // => "hello!"
})
```


## 九、diff算法

## 十、响应式原理
详见Vue2.0进阶一文

## 十一、new Vue 初始化做了什么

### 1. 先找到 Vue 的构造函数

Vue 构造函数在 /src/core/instance/index.js

```js
import { initMixin } from './init'

// Vue 构造函数
function Vue (options) {
  // 调用 Vue.prototype._init 方法，该方法是在 initMixin 中定义的
  this._init(options)
}

// 定义 Vue.prototype._init 方法
initMixin(Vue)

export default Vue
```


### 2. /src/core/instance/init.js

```js
/**
 * 定义 Vue.prototype._init 方法 
 * @param {*} Vue Vue 构造函数
 */
export function initMixin (Vue: Class<Component>) {
  // 负责 Vue 的初始化过程
  Vue.prototype._init = function (options?: Object) {
    // vue 实例
    const vm: Component = this
    // 每个 vue 实例都有一个 _uid，并且是依次递增的
    vm._uid = uid++

    // a flag to avoid this being observed
    vm._isVue = true
    // 处理组件配置项
    if (options && options._isComponent) {
      /**
       * 每个子组件初始化时走这里，这里只做了一些性能优化
       * 将组件配置对象上的一些深层次属性放到 vm.$options 选项中，以提高代码的执行效率
       */
      initInternalComponent(vm, options)
    } else {
      /**
       * 初始化根组件时走这里，合并 Vue 的全局配置到根组件的局部配置，比如 Vue.component 注册的全局组件会合并到 根实例的 components 选项中
       * 至于每个子组件的选项合并则发生在两个地方：
       *   1、Vue.component 方法注册的全局组件在注册时做了选项合并
       *   2、{ components: { xx } } 方式注册的局部组件在执行编译器生成的 render 函数时做了选项合并，包括根组件中的 components 配置
       */
      vm.$options = mergeOptions(
        resolveConstructorOptions(vm.constructor),
        options || {},
        vm
      )
    }
    /* istanbul ignore else */
    if (process.env.NODE_ENV !== 'production') {
      // 设置代理，将 vm 实例上的属性代理到 vm._renderProxy
      initProxy(vm)
    } else {
      vm._renderProxy = vm
    }
    // expose real self
    vm._self = vm
    // 初始化组件实例关系属性，比如 $parent、$children、$root、$refs 等
    initLifecycle(vm)
    /**
     * 初始化自定义事件，这里需要注意一点，所以我们在 <comp @click="handleClick" /> 上注册的事件，监听者不是父组件，
     * 而是子组件本身，也就是说事件的派发和监听者都是子组件本身，和父组件无关
     */
    initEvents(vm)
    // 解析组件的插槽信息，得到 vm.$slot，处理渲染函数，得到 vm.$createElement 方法，即 h 函数
    initRender(vm)
    // 调用 beforeCreate 钩子函数
    callHook(vm, 'beforeCreate')
    // 初始化组件的 inject 配置项，得到 result[key] = val 形式的配置对象，然后对结果数据进行响应式处理，并代理每个 key 到 vm 实例
    initInjections(vm) // resolve injections before data/props
    // 数据响应式的重点，处理 props、methods、data、computed、watch
    initState(vm)
    // 解析组件配置项上的 provide 对象，将其挂载到 vm._provided 属性上
    initProvide(vm) // resolve provide after data/props
    // 调用 created 钩子函数
    callHook(vm, 'created')

    // 如果发现配置项上有 el 选项，则自动调用 $mount 方法，也就是说有了 el 选项，就不需要再手动调用 $mount，反之，没有 el 则必须手动调用 $mount
    if (vm.$options.el) {
      // 调用 $mount 方法，进入挂载阶段
      vm.$mount(vm.$options.el)
    }
  }
}
```
### 3. 初始化过程

* 处理组件配置项
  * 初始化根组件时, 合并options选项
  * 初始化每个子组件时做了一些性能优化，将组件配置对象上的一些深层次属性放到 vm.$options 选项中，以提高代码的执行效率
* 初始化组件实例的关系属性，比如 $parent、$children、$root、$refs 等
* 初始化自定义事件
* 初始化插槽
* 调用 beforeCreate 钩子函数
* 初始化 inject 选项
* 处理 props、methods、data、computed、watch 等选项
* 解析组件配置项上的 provide 对象，将其挂载到 vm._provided 属性上
* 调用 created 钩子函数
* 如果有 `el` 属性，则调用 `vm.$mount` 方法挂载 `vm`, 不存在 `el` 的时候不挂载 , 需要手动挂载。
* 接下来则进入挂载阶段

## 十二、参考资料

- [Vue 初始化过程](https://blog.csdn.net/m0_48721669/article/details/118721323)
- [new Vue()都做了什么](https://www.jianshu.com/p/69127f00233a)


