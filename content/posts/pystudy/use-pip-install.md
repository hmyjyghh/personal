`pip install -e .` 和 `pip install .` 的主要区别在于安装模式，这对于开发阶段非常重要。

## 主要区别对比

| 特性 | `pip install -e .` (开发模式) | `pip install .` (普通安装) |
|------|-----------------------------|---------------------------|
| **安装方式** | 创建链接到源码目录 | 复制文件到 site-packages |
| **修改代码** | **立即生效**，无需重新安装 | 需要重新运行 `pip install .` |
| **磁盘空间** | 节省空间（不复制文件） | 占用额外空间（复制文件） |
| **适用场景** | **开发阶段** | **生产环境** |
| **卸载** | `pip uninstall package` | `pip uninstall package` |

## 详细解释

### `pip install -e .` (开发模式/可编辑模式)
- `-e` 表示 "editable"（可编辑）
- 在 `site-packages` 中创建一个链接指向你的源码目录
- **修改代码后立即生效**，无需重新安装
- 非常适合包开发和调试

```bash
# 开发时使用，修改代码后立即生效
pip install -e .
```

### `pip install .` (普通安装)
- 将包文件复制到 Python 的 `site-packages` 目录
- 修改源码后需要重新安装才能生效
- 适合最终部署和生产环境

```bash
# 生产环境使用，安装稳定版本
pip install .
```

## 实际例子

假设你在开发一个名为 `mypackage` 的包：

```bash
# 开发模式：修改代码立即生效
cd /path/to/mypackage
pip install -e .

# 修改 mypackage/module.py 后，更改立即生效
# 无需重新安装
```

```bash
# 普通安装：修改后需要重新安装
cd /path/to/mypackage
pip install .

# 修改 mypackage/module.py 后，需要重新运行：
pip install .  # 更改才会生效
```

## 在 PEFT 项目中的建议

对于 PEFT 项目，**推荐使用开发模式**：

```bash
cd /mnt/workspace/peft
pip install -e .
```

这样当你：
- 修改 PEFT 源码时
- 调试训练脚本时
- 测试新功能时

所有更改都会立即生效，无需反复重新安装包。

## 验证安装模式

```bash
# 检查安装模式
pip list | grep peft

# 开发模式会显示路径信息
peft                      0.10.0               /mnt/workspace/peft

# 普通安装只显示版本号
peft                      0.10.0
```

**总结**：在开发阶段总是使用 `pip install -e .`，只有在部署到生产环境时才使用 `pip install .`。