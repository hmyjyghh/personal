## vue 原理部分

### 1. vue 双向绑定原理

- A. 数据劫持，Object.defineProperty getter setter
- B. 依赖收集
- C. 发布-订阅模式
- D. 虚拟 DOM（Virtual DOM）
- E. Watcher 和 Dep

1. 数据劫持

- Vue初始化过程中，Vue会递归遍历对象的每个属性，并使用Object.defineProperty()方法为这些属性设置getter和setter。
- 这样，当数据发生变化时，setter会被触发，进而通知所有订阅者进行视图更新。

2. 依赖收集（Dependency Collection）
在 getter 被触发时，它会将当前的 watcher（观察者）添加到该属性的依赖列表中。这样，当属性值发生变化时，所有依赖于这个属性的 watcher 都会被通知。

例如，在模板中每次访问某个数据属性时，Vue 会自动记录当前正在渲染的组件作为一个依赖。

3. 发布-订阅模式（Publish-Subscribe Pattern）
当数据变化时，setter 会被触发，它会通知所有依赖于这个属性的 watcher。这些 watcher 会触发它们绑定的回调函数，从而更新 DOM 或执行其他逻辑。

4. 虚拟 DOM（Virtual DOM）
Vue 使用虚拟 DOM 来最小化真实 DOM 的操作。当数据变化时，Vue 会使用虚拟 DOM 来计算最小的更新范围，然后将这些变化应用到真实的 DOM 上。这提高了性能，尤其是在处理大量数据和复杂视图时。

5. Watcher 和 Dep（依赖）
在 Vue 中，每一个组件实例都有其自己的 watcher 实例。
这些 watcher 负责观察数据的变化。Dep 是用来管理依赖的类，每个属性都有一个对应的 Dep 实例。
当属性被访问时，当前正在计算的 watcher 会被添加到该属性的依赖列表中。

### 2. Vue 的响应式原理中 Object.defineProperty 有什么缺陷？

为什么在 Vue3.0 采用了 Proxy，抛弃了 Object.defineProperty？

- Object.defineProperty 无法监控到数组下标的变化，导致通过数组下标添加元素，不能实时响应；
- Object.defineProperty 只能劫持对象的属性，从而需要对每个对象，每个属性进行遍历，如果，属性值是对象，还需要深度遍历。
Proxy 可以劫持整个对象，并返回一个新的对象。
- Proxy 不仅可以代理对象，还可以代理数组。还可以代理动态增加的属性。

### 3. 双向绑定和 vuex 是否冲突

在严格模式下直接使用确实会有问题。

在默认情况下，v-model 和 Vuex 并不直接冲突。然而，如果在不恰当地使用它们的情况下，可能会出现一些混淆或不一致。主要问题通常出现在以下方面：

1. 直接修改 Vuex 中的状态：

使用 v-model 直接在模板中修改 Vuex 中的状态（例如，通过 v-model="someState" 直接绑定到 Vuex 的一个 state），这通常不被推荐。因为这违反了 Vuex 的单向数据流原则。Vuex 的 state 应该通过提交 mutation 来更新，而不是直接修改。

2. 局部状态与全局状态混淆：

在组件中使用 v-model 时，如果该组件同时需要使用 Vuex 中的状态，可能会导致逻辑上的混乱。例如，如果组件的某个输入字段同时需要绑定到 Vuex 状态和本地数据属性上，这会导致难以追踪和维护的数据流。

解决方案
使用计算属性：

当需要在组件中使用 Vuex 状态时，可以通过计算属性来创建一个基于 Vuex 状态的本地属性，然后在模板中使用 v-model 绑定到这个计算属性上。

解决方案： 
```js
<input v-model="message" />

computed: {
	message: {
		set(value) {
			this.$store.dispatch('updateMessage', value);
		},
		get() {
			Return this.$store.state.obj.message
		}
	}
}
mutations: {
	UPDATE_MESSAGE(state, v) {
		state.obj.message = v;
	}
}
actions: {
	update_message({
		commit
	}, v) {
		commit('UPDATE_MESSAGE', v);
	}
}
```

使用辅助函数：

对于表单输入，可以使用 Vuex 的辅助函数 mapGetters 和 mapActions 或 mapMutations 来简化代码：

```js
<template>
  <input v-model="value" />
</template>
 
<script>
import { mapGetters, mapActions } from 'vuex';
 
export default {
  computed: {
    ...mapGetters(['value'])
  },
  methods: {
    ...mapActions(['updateValue'])
  }
}
</script>
```

### 4. Vue3.0 是如何变得更快的？

1. diff 方法优化 Vue2.x 中的虚拟 dom 是进行全量的对比。 
2. Vue3.0 中新增了静态标记（PatchFlag）：
  - 在与上次虚拟结点进行对比的时候，只对比带有 patch flag 的节点，并且可以通过 flag 的信息 得知当前节点要对比的具体内容化。
  - hoistStatic 静态提升 Vue2.x : 无论元素是否参与更新，每次都会重新创建。 
  - Vue3.0 : 对不参与更新的元素，只会被创建一次，之后会在每次渲染时 候被不停的复用。 
3. cacheHandlers 事件侦听器缓存 默认情况下 onClick 会被视为动态绑定，所以每次都会去追踪它的 变化但是因为是同一个函数，所以没有追踪变化，直接缓存起来复用即可。


### 5. nextTick 原理

- 异步
- 事件循环


### 6. HMR 热更新原理

1. websocket



