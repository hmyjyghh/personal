### 将本地文件夹上传到gitee

如果你的项目还是一个普通文件夹，从未使用过 Git。

#### 步骤 1：在 Gitee 上创建新仓库


#### 步骤 2：在本地初始化 Git 并提交

在本地项目文件夹根目录下，打开命令行：

```bash
# 1. 初始化本地 Git 仓库
git init

# 2. 将所有文件添加到暂存区
git add .

# 3. 提交到本地仓库，并添加提交信息
git commit -m "first commit"
```

#### 步骤 3：关联远程仓库并推送

这一步和情况一的步骤 2、步骤 3 完全相同。

```bash
git remote add origin https://gitee.com/your_username/your_repo_name.git
# git remote add origin https://gitee.com/ghh_/doubao-valid.git
git push -u origin "master" # 或 "main"
```

---


## 设置永久追踪关系（后续可直接 `git pull`）

将本地 `master` 分支与远程 `hmblog/master` 绑定追踪关系：
```bash
git branch --set-upstream-to=hmblog/master master
```
如果想追踪 `main` 分支（GitHub 新仓库默认主分支是 `main`）：
```bash
git branch --set-upstream-to=hmblog/main master
```
设置完成后，后续直接执行 `git pull` 即可自动拉取对应远程分支的代码。


## 删除不想上传git仓库的跟踪

```bash
# 删除跟踪，但保留本地文件
git rm --cached -r .trae
git rm --cached -r .vscode

# 或者删除跟踪并同时删除本地文件
git rm -r .trae
git rm -r .vscode

# 提交更改
git commit -m "Remove .trae and .vscode from tracking"

# 推送到远程仓库
git push origin <你的分支名>
# 例如：git push origin main
```

## 全局 Git 账号是公司账号，而你现在处于个人项目目录 `F:\ghh\github\Build-in-public\build-in-public` 下。

为了在这个仓库固定使用个人账号（`17154...` 或 `hmyjyghh`），你只需要**在当前目录下执行局部配置命令**即可。Git 会优先读取局部配置，从而覆盖全局配置。

以下是具体操作：

### 1. 临时/单个项目切换（最直接方案）
由于你已经在 PowerShell 中进入了该项目目录，直接运行以下命令（请替换为你实际注册 GitHub/Gitee 的邮箱）：

**如果固定用 `hmyjyghh` (GitHub)：**
```powershell
git config user.name "hmyjyghh"
git config user.email "你的GitHub注册邮箱"
```

**如果固定用 `17154...` (Gitee)：**
```powershell
git config user.name "17154..."
git config user.email "你的Gitee注册邮箱"
```
*注：不加 `--global` 参数时，默认就是 `--local`，配置仅对当前仓库生效，写入 `.git/config` 文件中。*

---

### 2. 进阶：按目录自动切换（一劳永逸方案）
如果你经常在公司项目和个人项目之间切换，为了避免每次都要手动配置，或者忘记配置导致提交到了错误的账号，强烈建议使用 Git 的 `includeIf` 特性进行**目录隔离**。

**操作步骤：**

1. **创建个人配置文件**：在用户主目录（`C:\Users\你的用户名\`）下创建 `.gitconfig-personal` 文件，写入你的个人账号信息：
   ```ini
   [user]
       name = hmyjyghh
       email = 你的GitHub注册邮箱
   ```

2. **修改全局配置文件**：打开全局的 `.gitconfig` 文件，在末尾加入以下规则：
   ```ini
   [includeIf "gitdir/i:F:/ghh/github/"]
       path = ~/.gitconfig-personal
   ```
   *说明：这表示只要是在 `F:/ghh/github/` 目录及其子目录下的 Git 仓库，都会自动使用 `.gitconfig-personal` 里的账号信息。*

这样设置后，以后放在 `F:\ghh\github\` 下的所有项目都会自动使用个人账号，而其他目录（如公司项目）依然默认使用你的全局公司账号，彻底杜绝串号问题。


## git config 操作

```bash
git config user.name "你的用户名"; git config user.email "你的新号邮箱"
```

## 修改 git 仓库地址

```bash
git remote set-url origin <新仓库地址>; git remote -v
```
