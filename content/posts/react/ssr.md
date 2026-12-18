## React SSR 服务端渲染

### 1. react-dom/server

```js
// server/entry-server.js
import { renderToString } from 'react-dom/server';
import App from '../shared/App';

export function render() {
  const html = renderToString(<App />);
  return { html };
}
```