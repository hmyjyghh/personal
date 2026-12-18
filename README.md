# 寒梦 · Build in Public

一个**零构建**的个人站点：公开在做的 GitHub 仓库 + 196 篇大模型应用开发学习笔记。
没有 Node、没有打包器、没有框架，Markdown 在浏览器里渲染。

## 快速开始

```bash
cd new-model-blog
python -m http.server 8000
```

打开 <http://localhost:8000/index.html>。

> 必须用静态服务器打开。文章页通过 `fetch()` 读取 Markdown，直接双击
> `post.html`（`file://`）会被浏览器拦截。

## 目录结构

```
new-model-blog/
├── index.html              首页：项目 / 技术地图 / 笔记库 / 长文 / 动态 / 关于
├── post.html               文章页，post.html?id=<分类>/<文件名>
├── .nojekyll               GitHub Pages 关闭 Jekyll 处理
├── assets/
│   ├── styles.css          视觉层（沿用参考站的排版与配色）
│   ├── site.js             通用交互：主题、导航、reveal、卡片倾斜、计数动画
│   ├── blog.css            博客组件：笔记卡、正文排版、目录、灯箱、相关笔记
│   ├── blog.js             首页渲染层
│   ├── blog-post.js        文章页渲染层
│   ├── favicon.svg / logo.png
│   ├── images/             196 篇文章用到的配图（130 个文件）
│   └── vendor/             marked / DOMPurify / highlight.js 的本地副本
├── content/posts/          Markdown 原文，按 9 个分类目录存放
│   ├── modelstudy/  agent/  mcpstudy/  pystudy/  algorithm/
│   └── other/       react/  reactnative/  vue/
├── data/
│   ├── posts.js            window.BLOG_POSTS —— 由脚本生成，勿手改
│   ├── projects.js         window.GH_PROJECTS —— 由脚本生成，勿手改
│   └── projects.json       GitHub API 的本地缓存，离线时回落到它
└── tools/                  维护脚本，见下
```

## 加一篇笔记

1. 把 Markdown 放进 `content/posts/<分类>/`，文件名即文章 `id` 的一部分。
   图片放到 `assets/images/<分类>/<文章>/`，正文里写绝对路径 `/assets/images/...`。
2. 重新生成索引：

   ```bash
   python tools/build_index.py
   ```

3. 刷新页面。首页搜索、主题地图计数、长文榜、上下篇都会自动跟上。

标题的取值顺序：`tools/build_index.py` 里的 `TITLE_OVERRIDES` → 旧 VuePress 的
sidebar / postSlug 配置 → frontmatter 的 `title` → 正文第一个标题 → 文件名转中文。
日期取旧仓库的 git 提交时间，取不到时回落到文件修改时间。

正文里指向另一篇笔记，写从 `content/posts/` 起算的路径即可，渲染时会自动换成
文章页链接：`[LangChain 实战](/content/posts/modelstudy/langchain-agent-practice.md)`。

## 维护脚本

| 脚本 | 作用 | 何时运行 |
| --- | --- | --- |
| `tools/build_index.py` | 扫描 `content/posts/` 生成 `data/posts.js`，读取 GitHub API（带缓存）生成 `data/projects.js` | 增删改文章后 |
| `tools/fix_image_refs.py` | 修历史遗留的图片路径：`/myblog/images/` 前缀、扩展名写错、目录层级丢失（按文件名回捞） | 从旧站批量导入后 |
| `tools/migrate.py` | 一次性迁移脚本，从同级 `model-blog/docs/` 拷贝文章与静态资源并重写路径 | 已完成，保留备查 |
| `tools/fetch_vendor.py` | 下载 marked / DOMPurify / highlight.js 到 `assets/vendor/` | 升级依赖时 |
| `tools/check_site.py` | 自检：索引完整性、标题重复、缺图清单、正文内链与页面资源是否解析得到（有问题时退出码非 0） | 提交前 |

`build_index.py` 只用标准库。断网时项目卡回落到 `data/projects.json` 的缓存，
不会失败。

## 渲染管线

```
post.html?id=modelstudy/rag
   └─ data/posts.js            找到这条记录的 md 路径
        └─ fetch(md)           取原始 Markdown
             └─ prepare()      剥 frontmatter，把 $...$ / \(...\) 数学式暂存成占位符
                  └─ marked    gfm + breaks 解析
                       └─ DOMPurify    清洗
                            └─ enhance()  标题锚点 / 代码高亮 + 语言标签 + 复制按钮 /
                                           表格横向滚动 / 图片懒加载 + 点击放大 /
                                           告警块样式 / 正文 .md 链接改写为文章页
                                 └─ buildToc()  右侧目录 + 滚动高亮
```

首页同理，但数据全部来自 `window.BLOG_POSTS`，Markdown 只在点进文章时才取。

## 已知情况

- **缺图**：旧站有 14 张配图（React 生命周期、Vue SSR、RN 环境等）从未提交进仓库，
  本地也找不到。文章里会显示「图片缺失：路径」的占位说明，把同名文件放进
  `assets/images/` 对应位置即可自动生效。
- **mermaid**：正文里的 mermaid 代码块保留源码，不加载渲染器（多 500KB 的代价换
  一个低频功能不值）。
- **数学公式**：`$...$` 与 `\(...\)` 以等宽文本原样呈现，不引入 KaTeX。
- **字体**：Instrument Serif / Manrope / Roboto Mono 走 Google Fonts CDN，离线时
  自动回落到系统中文字体栈，排版不塌。

## 站内跳转

首页支持带参数进入，方便从别处（README、社交、搜索引擎）直接落到某批笔记：

```
index.html?tag=RAG            按标签筛
index.html?category=modelstudy 按主题筛
index.html?q=milvus           预填搜索词
post.html?id=modelstudy/rag   打开某篇
```

在首页任意位置按 `/` 聚焦搜索框，`Esc` 清空。

## 部署

任何静态托管都行，仓库根目录就是站点根目录：

- **GitHub Pages**：Settings → Pages → Source 选分支根目录。`.nojekyll` 已在。
- **任意服务器**：把目录整体丢上去，或继续用 `python -m http.server 8000`。
  需要 `content/` 与 `data/` 可被 HTTP 访问（文章是运行时取的）。

无 CI、无构建产物、无环境变量。