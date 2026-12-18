## Context

### 一. Context
Context 提供了一种在组件之间共享此类值的方式，而不必显式地通过组件树的逐层传递 props

1. Context 让父组件可以为它下面的整个组件树提供数据
2. 使用 Context 深层传递参数

#### 使用步骤

- Step 1：创建 context

```js
// LevelContext.js

import { createContext } from 'react';

export const LevelContext = createContext(1);
```
- Step 2：使用 Context


```js
import { useContext } from 'react';
import { LevelContext } from './LevelContext.js';

export default function Heading({ children }) {
  const level = useContext(LevelContext);
  switch (level) {
    // ...
  }
}
```

- Step 3：提供 context

```js
// 把它们用 context provider 包裹起来  以提供 LevelContext 给它们：
import { LevelContext } from './LevelContext.js';

export default function Section({ level, children }) {
  return (
    <section className="section">
      <LevelContext.Provider value={level}>
        {children}
      </LevelContext.Provider>
    </section>
  );
}
```



### 二. Hooks 之 useContext



### 三. 将 reducer 与 context 搭配使用


### 四. 相关补充内容

createContext 用法，参数

```js
<LevelContext.Provider value={level + 1}>
</LevelContext.Provider>

// 中的value, 由于 context 让你可以从上层的组件读取信息，每个 Section 都会从上层的 Section 读取 level，并自动向下层传递 level + 1。

```