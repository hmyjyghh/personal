1. 创建一个名为 my_env 的环境，不指定 Python 版本：

```py
# conda create --name my_env
```

2. 创建一个名为 data_analysis 的环境，并安装 Python 3.10

```py
# conda create --name data_analysis python=3.10
```

3. deepseek 地址
[deepseek地址](https://chat.deepseek.com/a/chat/s/a35ce5cb-8522-491c-8367-ae523e813577)



## Linux 系统安装miniconda

[miniconda地址](https://www.anaconda.com/docs/getting-started/miniconda/install#linux-terminal-installer)

```bash
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh

bash Miniconda3-latest-Linux-x86_64.sh

conda --version

# 执行创建env 命令
conda create -n myenv python=3.12 -y

# 有报错的话，就按照给出的提示，让执行什么命令就执行下就行了


# 可选
conda config --set show_channel_urls yes


# 清除所有自定义镜像源（恢复默认）
conda config --remove-key channels
```