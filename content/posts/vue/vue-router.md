## 前端路由原理解析和实现

### 一. 什么是前端路由？

路由的概念来源于服务端，在服务端中路由描述的是 URL 与处理函数之间的映射关系。

在 Web 前端单页应用 SPA(Single Page Application)中，路由描述的是 URL 与 UI 之间的映射关系，这种映射是单向的，即 URL 变化引起 UI 更新（无需刷新页面）。

### 二. 如何实现前端路由？

要实现前端路由，需要解决两个核心：

- 如何改变 URL 却不引起页面刷新？

- 如何检测 URL 变化了？

常见的有两种, hash 和 history

1. hash 实现

- hash 是 URL 中 hash (#) 及后面的那部分，常用作锚点在页面内进行导航，改变 URL 中的 hash 部分不会引起页面刷新

- 通过 hashchange 事件监听 URL 的变化，改变 URL 的方式只有这几种：、
  - 通过浏览器前进后退改变 URL、
  - 通过`<a>`标签改变 URL、
  - 通过window.location改变URL，

这几种情况改变 URL 都会触发 hashchange 事件

2. history 实现

history 提供了 `pushState` 和 `replaceState` 两个方法，这两个方法改变 URL 的 path 部分不会引起页面刷新

history 提供类似 `hashchange` 事件的 `popstate` 事件，

但 popstate 事件有些不同：

- 通过浏览器前进后退改变 URL 时会触发 popstate 事件，

- 通过 `pushState/replaceState` 或`<a>`标签改变 URL 不会触发 popstate 事件。

但我们可以拦截 `pushState/replaceState`的调用和`<a>`标签的点击事件来检测 URL 变化，所以监听 URL 变化可以实现，只是没有 hashchange 那么方便。


### 三. JS前端路由实现

#### 基于 hash 实现

```html
<ul>
  <!-- 定义路由 -->
  <li><a href="#/home">home</a></li>
  <li><a href="#/about">about</a></li>

  <!-- 渲染路由对应的 UI -->
  <div id="routeView"></div>
</ul>
```

```js
// 页面加载完不会触发 hashchange，这里主动触发一次 hashchange 事件
window.addEventListener('DOMContentLoaded', onLoad)
// 监听路由变化
window.addEventListener('hashchange', onHashChange)

// 路由视图
var routerView = null

function onLoad() {
	console.log('onload'); // 改变hash 可根据是否执行onLoad 方法  来判断页面是否刷新了
	routerView = document.querySelector('#routeView')
	onHashChange()
}

// 路由变化时，根据路由渲染对应 UI
function onHashChange() {
	switch (location.hash) {
		case '#/home':
			routerView.innerHTML = 'Home'
			return
		case '#/about':
			routerView.innerHTML = 'About'
			return
		default:
			return
	}
}
```

#### 基于 history 实现

```html
<ul>
  <li><a href='/home'>home</a></li>
  <li><a href='/about'>about</a></li>

  <div id="routeView"></div>
</ul>
```

```js
// 页面加载完不会触发 popstate，这里主动触发一次 popstate 事件
window.addEventListener('DOMContentLoaded', onLoad)
// 监听路由变化
window.addEventListener('popstate', onPopState)

// 路由视图
var routerView = null

function onLoad() {
	routerView = document.querySelector('#routeView')
	onPopState()

	// 拦截 <a> 标签点击事件默认行为， 点击时使用 pushState 修改 URL并更新手动 UI，从而实现点击链接更新 URL 和 UI 的效果。
  // 拦截 <a> 标签的默认事件，阻止默认事件  并且手动触发 onPopState() 方法
	var linkList = document.querySelectorAll('a[href]')
	linkList.forEach(el => el.addEventListener('click', function(e) {
		e.preventDefault()
		history.pushState(null, '', el.getAttribute('href'))
		onPopState()
	}))
}

// 路由变化时，根据路由渲染对应 UI
function onPopState() {
	switch (location.pathname) {
		case '/home':
			routerView.innerHTML = 'Home'
			return
		case '/about':
			routerView.innerHTML = 'About'
			return
		default:
			return
	}
}
```

### 四. React 前端路由实现

#### 基于 hash 实现

```jsx
<BrowserRouter>
  <ul>
    <li>
      <Link to="/home">home</Link>
    </li>
    <li>
      <Link to="/about">about</Link>
    </li>
  </ul>

  <Route path="/home" render={() => <h2>Home</h2>} />
  <Route path="/about" render={() => <h2>About</h2>} />
</BrowserRouter>
```

```js
export default class BrowserRouter extends React.Component {
  state = {
    currentPath: utils.extractHashPath(window.location.href)
  };

  onHashChange = e => {
    const currentPath = utils.extractHashPath(e.newURL);
    console.log("onHashChange:", currentPath);
    this.setState({ currentPath });
  };

  componentDidMount() {
    window.addEventListener("hashchange", this.onHashChange);
  }

  componentWillUnmount() {
    window.removeEventListener("hashchange", this.onHashChange);
  }

  render() {
    return (
      <RouteContext.Provider value={{currentPath: this.state.currentPath}}>
        {this.props.children}
      </RouteContext.Provider>
    );
  }
}
```

Link 实现

```js
export default ({ to, ...props }) => <a {...props} href={"#" + to} />;
```

#### 基于 history 实现

```jsx
<HistoryRouter>
  <ul>
    <li>
      <Link to="/home">home</Link>
    </li>
    <li>
      <Link to="/about">about</Link>
    </li>
  </ul>

  <Route path="/home" render={() => <h2>Home</h2>} />
  <Route path="/about" render={() => <h2>About</h2>} />
</HistoryRouter>
```

```js
export default class HistoryRouter extends React.Component {
  state = {
    currentPath: utils.extractUrlPath(window.location.href)
  };

  onPopState = e => {
    const currentPath = utils.extractUrlPath(window.location.href);
    console.log("onPopState:", currentPath);
    this.setState({ currentPath });
  };

  componentDidMount() {
    window.addEventListener("popstate", this.onPopState);
  }

  componentWillUnmount() {
    window.removeEventListener("popstate", this.onPopState);
  }

  render() {
    return (
      <RouteContext.Provider value={{currentPath: this.state.currentPath, onPopState: this.onPopState}}>
        {this.props.children}
      </RouteContext.Provider>
    );
  }
}
```



### 五. Vue 前端路由实现

#### 基于hash实现
```html
<div>
  <ul>
    <li><router-link to="/home">home</router-link></li>
    <li><router-link to="/about">about</router-link></li>
  </ul>
  <router-view></router-view>
</div>
```

```js
const routes = {
  '/home': {
    template: '<h2>Home</h2>'
  },
  '/about': {
    template: '<h2>About</h2>'
  }
}

const app = new Vue({
  el: '.vue.hash',
  components: {
    'router-view': RouterView,
    'router-link': RouterLink
  },
  beforeCreate () {
    this.$routes = routes
  }
})
```

router-view 实现
```js
<template>
  <component :is="routeView" />
</template>

<script>
import utils from '~/utils.js'
export default {
  data () {
    return {
      routeView: null
    }
  },
  created () {
    this.boundHashChange = this.onHashChange.bind(this)
  },
  beforeMount () {
    window.addEventListener('hashchange', this.boundHashChange)
  },
  mounted () {
    this.onHashChange()
  },
  beforeDestroy() {
    window.removeEventListener('hashchange', this.boundHashChange)
  },
  methods: {
    onHashChange () {
      const path = utils.extractHashPath(window.location.href)
      this.routeView = this.$root.$routes[path] || null
      console.log('vue:hashchange:', path)
    }
  }
}
</script>
```


router-link 实现
```js
<template>
  <a @click.prevent="onClick" href=''><slot></slot></a>
</template>

<script>
export default {
  props: {
    to: String
  },
  methods: {
    onClick () {
      window.location.hash = '#' + this.to
    }
  }
}
</script>
```

#### 基于history实现
```html
<div>
  <ul>
    <li><router-link to="/home">home</router-link></li>
    <li><router-link to="/about">about</router-link></li>
  </ul>
  <router-view></router-view>
</div>
```

```js
const routes = {
  '/home': {
    template: '<h2>Home</h2>'
  },
  '/about': {
    template: '<h2>About</h2>'
  }
}

const app = new Vue({
  el: '.vue.history',
  components: {
    'router-view': RouterView,
    'router-link': RouterLink
  },
  created () {
    this.$routes = routes
    this.boundPopState = this.onPopState.bind(this)
  },
  beforeMount () {
    window.addEventListener('popstate', this.boundPopState) 
  },
  beforeDestroy () {
    window.removeEventListener('popstate', this.boundPopState) 
  },
  methods: {
    onPopState (...args) {
      this.$emit('popstate', ...args)
    }
  }
})
```

router-view 实现：
```js
<template>
  <component :is="routeView" />
</template>

<script>
import utils from '~/utils.js'
export default {
  data () {
    return {
      routeView: null
    }
  },
  created () {
    this.boundPopState = this.onPopState.bind(this)
  },
  beforeMount () {
    this.$root.$on('popstate', this.boundPopState)
  },
  beforeDestroy() {
    this.$root.$off('popstate', this.boundPopState)
  },
  methods: {
    onPopState (e) {
      const path = utils.extractUrlPath(window.location.href)
      this.routeView = this.$root.$routes[path] || null
      console.log('[Vue] popstate:', path)
    }
  }
}
</script>
```


router-link 实现：
```js
<template>
  <a @click.prevent="onClick" href=''><slot></slot></a>
</template>

<script>
export default {
  props: {
    to: String
  },
  methods: {
    onClick () {
      history.pushState(null, '', this.to)
      this.$root.$emit('popstate')
    }
  }
}
</script>
```

### 六. 参考资料
- [pushState](https://developer.mozilla.org/zh-CN/docs/Web/API/History/pushState)
- [前端路由原理解析和实现](https://www.cnblogs.com/lguow/p/10921564.html)