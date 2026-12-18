## 项目相关

### 自动生成 YAML 文件

1. 自动生成 YAML 文件核心是借助成熟的 YAML 解析库
2. 将 Python 中的数据结构（字典、列表等）序列化为符合 YAML 语法的文本并写入文件。

```py
# 推荐使用PyYAML（最常用）或 ruamel.yaml
# 安装PyYAML（基础版）
pip install pyyaml

# 安装ruamel.yaml（进阶版，推荐大型项目）
pip install ruamel.yaml
```


#### 场景 1：基础自动生成（适用于简单配置）

```py
import yaml
from pathlib import Path

def generate_basic_yaml(output_path: str):
    """
    生成基础的YAML配置文件
    :param output_path: YAML文件输出路径（如configs/app.yaml）
    """
    # 1. 定义要写入YAML的配置数据（Python字典/列表）
    config_data = {
        "app": {
            "name": "big_project",
            "version": "1.0.0",
            "debug": False
        },
        "database": {
            "host": "127.0.0.1",
            "port": 3306,
            "username": "admin",
            "password": "${DB_PASSWORD}",  # 大型项目常用占位符
            "tables": ["users", "orders"]
        },
        "logging": {
            "level": "INFO",
            "file_path": "/var/log/app.log"
        }
    }

    # 2. 确保输出目录存在（大型项目必备，避免路径不存在报错）
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # 3. 将Python数据写入YAML文件
    with open(output_file, 'w', encoding='utf-8') as f:
        # default_flow_style=False：禁用流式格式，生成更易读的块状YAML
        # sort_keys=False：保留字典键的原始顺序（PyYAML 5.1+支持）
        yaml.dump(
            config_data,
            f,
            default_flow_style=False,
            sort_keys=False,
            allow_unicode=True,
            indent=2  # 缩进2个空格，符合YAML规范
        )

# 调用示例：生成项目核心配置文件
generate_basic_yaml("configs/app_config.yaml")
```


#### 场景 2：大型项目进阶生成（动态配置、多环境）

```py
import yaml
import argparse
from pathlib import Path
from typing import Dict, Any

# 定义多环境基础配置模板（大型项目可抽离为单独模块）
ENV_TEMPLATES = {
    "dev": {
        "app": {"debug": True, "log_level": "DEBUG"},
        "database": {"host": "dev-db.example.com", "port": 3306}
    },
    "test": {
        "app": {"debug": False, "log_level": "INFO"},
        "database": {"host": "test-db.example.com", "port": 3306}
    },
    "prod": {
        "app": {"debug": False, "log_level": "WARNING"},
        "database": {"host": "prod-db.example.com", "port": 3306}
    }
}

def load_custom_config(override_path: str) -> Dict[str, Any]:
    """加载自定义配置覆盖项（大型项目常用）"""
    if Path(override_path).exists():
        with open(override_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or {}
    return {}

def generate_env_yaml(env: str, output_path: str, override_path: str = None):
    """
    为指定环境生成YAML配置文件（大型项目核心用法）
    :param env: 环境名称（dev/test/prod）
    :param output_path: 输出路径
    :param override_path: 自定义配置覆盖文件路径
    """
    if env not in ENV_TEMPLATES:
        raise ValueError(f"不支持的环境：{env}，可选值：{list(ENV_TEMPLATES.keys())}")

    # 1. 基础配置
    final_config = ENV_TEMPLATES[env].copy()

    # 2. 合并自定义覆盖配置（大型项目常用的配置合并逻辑）
    if override_path:
        custom_config = load_custom_config(override_path)
        # 简单的字典合并（复杂场景可使用deepmerge库）
        final_config["app"].update(custom_config.get("app", {}))
        final_config["database"].update(custom_config.get("database", {}))

    # 3. 动态添加运行时信息（如生成时间、项目版本）
    final_config["meta"] = {
        "generated_at": str(Path().cwd()),
        "env": env,
        "python_version": "3.10+"
    }

    # 4. 写入文件
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        yaml.dump(
            final_config,
            f,
            default_flow_style=False,
            sort_keys=False,
            allow_unicode=True,
            indent=2
        )
    print(f"✅ 环境[{env}]的YAML配置已生成：{output_file}")

if __name__ == "__main__":
    # 大型项目通常通过命令行参数控制生成逻辑
    parser = argparse.ArgumentParser(description="自动生成环境YAML配置")
    parser.add_argument("--env", required=True, choices=["dev", "test", "prod"], help="目标环境")
    parser.add_argument("--output", required=True, help="输出文件路径")
    parser.add_argument("--override", help="自定义覆盖配置文件路径")
    args = parser.parse_args()

    # 执行生成
    generate_env_yaml(args.env, args.output, args.override)
```

#### 使用示例

```py
# 生成开发环境配置
python generate_config.py --env dev --output configs/dev.yaml

# 生成生产环境配置，并使用自定义覆盖文件
python generate_config.py --env prod --output configs/prod.yaml --override configs/prod_override.yaml
```
