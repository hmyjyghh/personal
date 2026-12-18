## 最简流程

### 快速安装

- 在powershell 里执行

```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 使用流程

```bash
# 1. 建项目目录
mkdir myproj && cd myproj

# 2. 初始化（生成 pyproject.toml）
uv init

# 3. 添加依赖（会写到 pyproject.toml）
uv add requests pandas

# 4. 一键创建环境 + 安装依赖
uv sync
```
