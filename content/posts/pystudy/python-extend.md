### VSCode 中有哪些格式化 python 文件的插件


在 Visual Studio Code (VSCode) 中，有多个优秀的插件（扩展）可用于格式化 Python 代码。
一些主流且广泛使用的格式化工具及其对应的 VSCode 插件：

---

### 1. **Python 官方扩展（由 Microsoft 提供）**
- **名称**：[Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python)
- **说明**：这是使用 Python 开发的必备扩展，内置对多种格式化工具的支持。
- **支持的格式化工具**：
  - autopep8
  - black
  - yapf

> 安装此扩展后，你可以在设置中指定默认的格式化工具。

---

### 2. **Black Formatter**
- **名称**：[Black Formatter](https://marketplace.visualstudio.com/items?itemName=ms-python.black-formatter)
- **说明**：由 Microsoft 官方维护，专为 Black 格式化工具设计的轻量级扩展。
- **特点**：
  - 与 Pylance 和 Python 扩展良好集成
  - 支持通过 `Ctrl+Shift+I` 或右键“Format Document”直接格式化
  - 自动检测项目中的 `pyproject.toml` 配置

> 推荐用于偏好 Black 风格（严格、一致、无配置）的项目。

---

### 3. **autopep8**
- 虽然没有独立的官方 VSCode 扩展，但可通过 **Python 扩展**调用。
- 需在系统或虚拟环境中安装：
  ```bash
  pip install autopep8
  ```
- 在 VSCode 设置中选择 `python.formatting.provider: "autopep8"`

---

### 4. **YAPF (Yet Another Python Formatter)**
- 同样通过 **Python 扩展**集成。
- 安装：
  ```bash
  pip install yapf
  ```
- 设置中选择 `python.formatting.provider: "yapf"`

---

### 5. **Ruff（新兴高性能工具）**
- **名称**：[Ruff](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff)
- **说明**：Ruff 不仅是一个 linter，还支持代码格式化（从 v0.1.0 起支持 `ruff format`）。
- **优势**：
  - 速度极快（用 Rust 编写）
  - 可替代 Black + Flake8 + isort 等多个工具
- 安装：
  ```bash
  pip install ruff
  ```
- 在 VSCode 中启用 Ruff 扩展后，可将其设为格式化提供者（需 VSCode 设置中配置）

> 注意：截至 2025 年底，Ruff 的格式化功能已稳定，越来越多项目开始采用。

---

### 如何配置默认格式化工具？

1. 打开 VSCode 设置（`Ctrl+,`）
2. 搜索 `python formatting provider`
3. 选择你偏好的工具（如 `black`、`yapf`、`autopep8` 或 `none`）
4. （可选）在 `settings.json` 中添加：
   ```json
   {
    "python.formatting.provider": "black",
    "editor.formatOnSave": true
   }
   ```

---

### 推荐组合（2026 年趋势）：
- **基础开发**：Microsoft Python 扩展 + Black Formatter
- **高性能/一体化**：Ruff 扩展（同时处理 linting 和 formatting）
- **传统项目兼容**：autopep8 或 yapf（根据项目规范）


## python 项目管理

### 极简工具：`pyproject-init`

专门用来生成 pyproject.toml 的轻量工具，只生成配置文件，不生成其他目录，适合只想补全配置的场景。

**使用步骤**：
```bash
# 安装
pip install pyproject-init

# 交互式生成 pyproject.toml
pyproject-init
```
工具会引导你填写项目名称、版本、依赖等信息，最后直接输出符合 PEP 621 规范的 `pyproject.toml`。

