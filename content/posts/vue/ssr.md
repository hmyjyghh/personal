## 服务端渲染

是指在服务器端将 Vue 组件渲染成 HTML 字符串，然后将其发送到客户端，客户端再将其激活为可交互的 Vue 应用。


### 整体流程
1. **客户端请求**：用户在浏览器中输入 URL 或者点击链接，向服务器发送 HTTP 请求。
2. **服务器渲染**：服务器接收到请求后，根据请求的 URL 匹配对应的路由，创建 Vue 实例，将 Vue 组件渲染为 HTML 字符串。
3. **发送 HTML**：服务器将渲染好的 HTML 字符串作为响应内容发送给客户端浏览器。
4. **客户端激活**：浏览器接收到 HTML 后，会先显示静态的 HTML 页面。同时，客户端的 JavaScript 代码开始加载并执行，将静态的 HTML 激活为可交互的 Vue 应用，这个过程也被称为“客户端激活”。




**1. 是为了解决SPA应用的2个缺点**

- 首屏渲染速度慢(首屏加载时间长)（因为模版渲染的动作由后端完成，前端直接能够拿到后端替换好的html 页面）
- 不利于SEO


**2. 常用技术方案**

- vue-server-renderer
- Nuxt.js

Node.js 通用框架
- Nuxt.js（Vue 生态）
- 简介：Nuxt.js 是基于 Vue.js 的服务端渲染框架，它为 Vue 开发者提供了简洁的语法和丰富的功能，帮助开发者快速搭建服务端渲染应用。

- 特点：
  - 自动生成路由配置，简化路由管理；
  - 支持多种渲染模式，如 SSR、SSG 等；
  - 内置了许多实用的插件和工具，如 Vuex 状态管理、Vue Router 路由等。


- React 中是用：Next.js


从服务器拿到的是一个完整的页面，我不用再去请求JSON数据，再进行等待渲染之类的操作。

### 基本使用

1. 新建工程

```js
vue create ssr
```

2. 安装依赖

- 渲染器 vue-server-renderer
- nodejs 服务器 express

```js
cnpm install vue-server-renderer express -D
```

3. 启动脚本

创建一个 express 服务器， 将 vue ssr 集成进来,

```js
// 在项目根目录下创建server 文件夹， 跟src目录同级
// ./server/index.js
const app = express()
// 创建渲染器
const render = require('vue-server-renderer').createRenderer()

// new一个Vue实例
const page = new Vue({
  template: '<div>hello, vue ssr!</div>',
})

app.get('/', async (req, res) => {
  try {
    const html = render.renderToString(page)
    console.log('html', html)
    res.send(html)
  } catch (err) {
    res.status(500).sned('服务器内部错误')
  }
})
```

4. 编写服务器启动脚本

路由

安装 vue-router

```js
npm i vue-router -s
```

配置

- 创建./src/router/index.js
- 创建 Index.vue、Detail.vue，更新 App.vue

```js
// ./src/router/index.js
import Vue from 'vue'
import Router from 'vue-router'

import Index from '@/components/Index'
import Detail from '@/components/Detail'

Vue.use(Router)

// 这里为什么不导出一个router实例哪？
// 每次用户请求都需要创建router实例
export default function createRouter() {
  return new Router({
    mode: 'history',
    routes: [
      { path: '/', component: Index },
      { path: '/detail', component: Detail },
    ],
  })
}
```

**入口**

app.js

```js
// 创建vue实例
import Vue from 'vue'
import App from './App.vue'
import createRouter from './router'

export default function createApp() {
  const router = createRouter()
  const app = new Vue({
    router,
    render: (h) => h(App),
  })
  return { app, router }
}
```

**服务端入口**

entry-server.js

```js
// 渲染首屏
import createApp from './app'

// context哪来的？
export default (context) => {
  return new Promise((resolve, reject) => {
    const { app, router } = createApp()
    // 进入首屏
    router.push(context.url)
    router.onReady(() => {
      resolve(app)
    }, reject)
  })
}
```

**客户端入口**

entry-client.js

```js
// 挂载、激活app
import createApp from './app'

const { app, router } = createApp()
router.onReady(() => {
  app.$mount('#app')
})
```

**webpack 打包**

安装依赖

```js
npm install webpack-node-externals lodash.merge -D
```

具体配置，vue.config.js

```js
// webpack插件
const VueSSRServerPlugin = require('vue-server-renderer/server-plugin')
const VueSSRClientPlugin = require('vue-server-renderer/client-plugin')
const nodeExternals = require('webpack-node-externals')
const merge = require('lodash.merge')

// 环境变量：决定入口是客户端还是服务端
const TARGET_NODE = process.env.WEBPACK_TARGET === 'node'
const target = TARGET_NODE ? 'server' : 'client'

module.exports = {
  css: {
    extract: false,
  },
  outputDir: './dist/' + target,
  configureWebpack: () => ({
    // 将 entry 指向应用程序的 server / client 文件
    entry: `./src/entry-${target}.js`,
    // 对 bundle renderer 提供 source map 支持
    devtool: 'source-map',
    // 这允许 webpack 以 Node 适用方式处理动态导入(dynamic import)，
    // 并且还会在编译 Vue 组件时告知 `vue-loader` 输送面向服务器代码(server-oriented code)。
    target: TARGET_NODE ? 'node' : 'web',
    node: TARGET_NODE ? undefined : false,
    output: {
      // 此处告知 server bundle 使用 Node 风格导出模块
      libraryTarget: TARGET_NODE ? 'commonjs2' : undefined,
    },
    // 外置化应用程序依赖模块。可以使服务器构建速度更快，并生成较小的 bundle 文件。
    externals: TARGET_NODE
      ? nodeExternals({
          // 不要外置化 webpack 需要处理的依赖模块。
          // 可以在这里添加更多的文件类型。例如，未处理 *.vue 原始文件，
          // 你还应该将修改 `global`（例如 polyfill）的依赖模块列入白名单
          whitelist: [/\.css$/],
        })
      : undefined,
    optimization: {
      splitChunks: undefined,
    },
    // 这是将服务器的整个输出构建为单个 JSON 文件的插件。
    // 服务端默认文件名为 `vue-ssr-server-bundle.json`
    plugins: [
      TARGET_NODE ? new VueSSRServerPlugin() : new VueSSRClientPlugin(),
    ],
  }),
  chainWebpack: (config) => {
    config.module
      .rule('vue')
      .use('vue-loader')
      .tap((options) => {
        merge(options, {
          optimizeSSR: false,
        })
      })
  },
}
```

**脚本配置**

安装依赖

```js
npm i cross-env -D
```

**定义创建脚本，package.json**

```js
"scripts": {
  "build:client": "vue-cli-service build",
  "build:server": "cross-env WEBPACK_TARGET=node vue-cli-service build --mode server",
  "build": "npm run build:server && npm run build:client"
}
```

**宿主文件**

最后需要定义宿主文件，创建./src/index.temp.html

**服务器启动文件**

修改服务器启动文件，所有路由都由 vue 接管，使用 bundle 渲染器生成内容，./server/index.js

### 流程梳理

1. 需要用express 启动一个服务器
2. 使用new Vue 初始化一个vue实例
3. 使用vue-server-renderer 的 renderToString 方法 将vue组件渲染为HTML字符串
3. 使用Vue的$mount('#app') 进行挂载，激活


### SPA

#### 1. 单页面应用

- 一般也成为 CSR(客户端渲染)
- SSR(服务端渲染), 一般也称为：多页面应用，简称MPA

由于HTML内容在服务器一次性生成出来,首屏加载快,搜索引擎也可以很方便的抓取页面信息。但同时SSR方案也会有
性能,开发受限等问题。


一、SPA 与 SSR 的核心对比

| 维度 | SPA（客户端渲染） | SSR（服务器端渲染） |
| ---- | ---- | ---- |
| 首屏加载速度 | 较慢（需下载 JS 并执行渲染） | 快（服务器直接返回完整 HTML） |
| SEO | 差（爬虫无法解析动态内容） | 好（HTML 内容完整） |
| 服务器压力 | 低（仅传输 JSON 数据） | 高（需实时渲染 HTML） |
| 开发复杂度 | 低（纯前端逻辑） | 高（需处理同构代码、环境差异） |
| 用户体验 | 好（无刷新交互） | 较好（首屏快，但后续跳转可能需重新渲染） |



二、SPA 的优化方案

1. 代码分割：利用 Webpack 的import()或React.lazy实现按需加载，减少初始 JS 体积。

```js
// React示例：动态加载组件
const DynamicComponent = React.lazy(() => import('./DynamicComponent'));
```

2. 预加载：使用<link rel="preload">提前加载关键资源。

```html
<link rel="preload" href="/main.js" as="script">
```

3. 骨架屏：展示占位内容，提升用户感知速度。

4. SEO 优化

- 预渲染：使用react-snap或prerender-spa-plugin生成静态 HTML 快照。
- 动态渲染服务：部署如 Puppeteer 的爬虫渲染服务，处理 SEO 请求。


三、SSR 的优化方案
1. 性能优化
- 缓存策略：
  - 页面缓存：对不常变化的页面缓存 HTML。
  - 组件缓存：使用react-ssr-prepass缓存高频组件。
- 负载均衡：结合 Nginx 分流请求，避免单点压力。

2. 开发优化
- 同构框架：
  - React 生态：Next.js（推荐）、Gatsby（SSG）。
  - Vue 生态：Nuxt.js、Quasar。

- 代码复用：通过window.__INITIAL_STATE__传递服务器端数据，避免重复请求。

```js
// 服务器端
res.send(`
  <html>
    <head>
      <script>window.__INITIAL_STATE__ = ${JSON.stringify(state)}</script>
    </head>
  </html>
`);

// 客户端
const initialState = window.__INITIAL_STATE__;
```

> 延伸问题

1. Next.js：使用 JSX（JavaScript XML）语法，这是一种 JavaScript 的语法扩展，允许在 JavaScript 代码中编写类似 XML 的结构。由于基于 React，它可以利用丰富的 React 生态系统，如 Redux、React Router 等。

2. Nuxt.js：使用 Vue.js 的模板语法，这种语法更加直观和简洁，适合初学者。它可以利用 Vue.js 的生态系统，如 Vuex、Vue Router 等。

四、混合渲染方案
1. 静态站点生成（SSG）
- 适用场景：内容固定的博客、文档等。
  - 工具：Gatsby（React）、Nuxt.js（Vue）。
  - 优势：兼具 SSR 的 SEO 和 SPA 的性能，构建时生成静态 HTML。

2. 混合渲染（CSR+SSR）
- 策略：
  - 首屏 SSR，提升 SEO 和首屏速度。
  - 后续页面 CSR，减少服务器压力。

- 实现

```js
// Next.js示例：动态路由SSR
export async function getServerSideProps() {
  // 服务器端获取数据
  const data = await fetchData();
  return { props: { data } };
}
```

### CSR Or SSR  怎么选 ？

| 项目需求 | 推荐方案 | 典型工具 |
| --- | --- | --- |
| 纯展示型网站（博客、官网） | SSG（静态站点生成） | Gatsby、Hugo |
| 动态内容 + SEO | SSR | Next.js、Nuxt.js |
| 高交互性应用（后台管理） | SPA | React、Vue |
| 复杂电商平台 | 混合渲染（SSR+CSR） | Next.js + React Query |


### CSR VS SSR

首先让我们看看 CSR 的过程（划重点，浏览器渲染原理基本流程）

![csr](/assets/images/ssr-csr.png)

过程如下：

1. 浏览器通过请求得到一个`HTML`文本
2. 渲染进程解析`HTML`文本，构建`DOM`树
3. 解析`HTML`的同时，如果遇到内联样式或者样式脚本，则下载并构建样式规则（`stytle rules`），若遇到`JavaScript` 脚本，则会下载执行脚本。
4. `DOM`树和样式规则构建完成之后，渲染进程将两者合并成渲染树（`render tree`）
5. 渲染进程开始对渲染树进行布局，生成布局树（`layout tree`）
6. 渲染进程对布局树进行绘制，生成绘制记录
7. 渲染进程的对布局树进行分层，分别栅格化每一层，并得到合成帧
8. 渲染进程将合成帧信息发送给`GPU`进程显示到页面中

很容易发现，`CSR` 的特点就是会在浏览器端的运行时去动态的渲染、更新 `DOM` 节点，特别是 `SPA` 应用来说，其模版 `HTML` 只有一个 `DIV`，然后是运行时（`React`，`Vue`，`Svelte` 等）动态的往里插入内容，这样的话各种 `BaiduSpider` 拿不到啥有效信息，自然 `SEO` 就不好了，项目一旦复杂起来， `bundle` 可能超乎寻常的大...这也是一个开销

那么`SSR` 呢，则是是服务端完成了渲染过程，将渲染完成的 `HTML` 字符串或者流返回给浏览器，就少了脚本解析、运行这一环节，理论上 `FP` 表现的更佳，`SEO` 同样

![csr vs ssr](/assets/images/ssr-csr1.png)

但其实，现在 `SSR` 也并没有大行其道，凡事有利有弊，`SSR` 也是有缺点的

1.  复杂，同构项目的代码复杂度直线上升，因为要兼容两种环境
2.  对服务端的开销大，既然 `HTML` 都是拼接好的，那么传输的数据肯定就大多了，同时，拿 `Node` 举例，在处理 `Computed` 密集型逻辑的时候是阻塞的，不得不上负载均衡、缓存策略等来提升
3.  CI/CD 更麻烦了，需要在一个 `Server` 环境，比如 `Node`

> 一般来说，ToB 的业务场景基本不需要 SSR，需要 SSR 的一定是对首屏或者 SEO 有强诉求的，不然没必要搞那么麻烦，简洁是避免麻烦的最佳实践，同时，随着浏览器发展，越来越快，爬虫也越来越智能，SSR 的场景在被压缩

`CSR` 和 `SSR` ，其实我们现今常见的渲染方案有 6-7 种吧！

![render](/assets/images/ssr-server.png)

注意，这里提到了 `hydration` 这个词，这是一个很棒的思路，对 `FP` 有帮助，但是不能提升 `TTI`

> 补充资料，务必精读
>
> [VUE SSR 指南（动手操练一下最佳）](https://ssr.vuejs.org/zh/#%E4%BB%80%E4%B9%88%E6%98%AF%E6%9C%8D%E5%8A%A1%E5%99%A8%E7%AB%AF%E6%B8%B2%E6%9F%93-ssr-%EF%BC%9F)

### 同构应用

我们以上面的指南为基础讲讲同构应用（因为同构应用算是比较复杂的了），通过同构应用让大家对 `SSR` 有一个更直观、立体的认识

首先需要了解什么是同构应用

> 一份代码，既可以客户端渲染，也可以服务端渲染

看看客户端渲染，对我们而言，基本可以这样概括：页面 = 模版 + 数据，应用 = 路由 + 页面

所以，同构，我们需要注意的是构了个啥？，就是 **路由**、**模版**、**数据**

![同构](/assets/images/ssr-source.png)

假定大家已经认真阅读并实际操练了 `VUE SSR` 指南，

现在就一些实践经验做一些补充：

1. 服务端的 `webpack` 不用关注 `CSS`，客户端会打包出来的，到时候推 `CDN`，然后改一下 `public path` 就好了

2. 服务端的代码不需要分 `chunk`，`Node` 基于内存一次性读取反而更高效

3. 如果有一些方法需要在特定的环境执行，比如客户端环境中上报日志，可以利用 `beforeMouted` 之后的生命周期都不会在服务端执行这一特点，当然也可以使用 `isBrowser` 这种判断

4. `CSR` 和 `SSR` 的切换和降级

```js
// 总有一些奇奇怪怪的场景，比如就只需要 CSR，不需要 SSR
// 或者在 SSR 渲染的时候出错了，页面最好不要崩溃啊，可以降级成 CSR 渲染，保证页面能够出来

// 互相切换的话，总得有个标识是吧，告诉我用 CSR 还是 SSR
// search 就不错，/demo?ssr=true
module.exports = function (req, res) {
  if (req.query.ssr === 'true') {
    const context = { url: req.url }
    renderer.renderToString(context, (err, html) => {
      if (err) {
        res.render('demo') // views 文件下的 demo.html
      }
      res.end(html)
    })
  } else {
    res.render('demo')
  }
}
```

5. `Axios` 封装，至少区分环境，在客户端环境是需要做代理的

`VUE-SSR` 优化方案：

1. 页面级别的缓存，比如 `nginx` `micro-caching`
2. 设置 `serverCacheKey`，如果相同，将使用缓存，组件级别的缓存
3. `CGI` 缓存，通过 `memcache` 等，将相同的数据返回缓存一下，注意设置缓存更新机制
4. 流式传输，但是必须在` asyncData` 之后，否则没有数据，说明也可能会被 `CGI` 耗时阻塞
5. 分块传输，这样前置的 `CGI` 完成就会渲染输出，但是这个方案难啊
6. [JSC](https://juejin.cn/post/6844903476120518670)，就是不用 `vue-loader`
