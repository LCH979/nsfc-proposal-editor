# 从 ZIP 首发到 GitHub，再维护下一版

第一次发布，从 A、B 中任选一条路线即可。A 适合用网页上传，B 适合经常维护。两条路线最后都在 GitHub 上发布 Release。下文以个人账号和 `main` 分支为例。

## 先分清两个同名文件夹

两个 ZIP 解压后，顶层文件夹都叫 `nsfc-proposal-editor`。请分别解压到不同位置，避免混在一起。

| 文件 | 打开文件夹先看到什么 | 用途 |
| --- | --- | --- |
| `nsfc-proposal-editor-v1.0.0.zip` | `README.md`、`skills/`、`docs/` 等 | 用里面的文件建仓库 |
| `nsfc-proposal-editor-skill-v1.0.0.zip` | `SKILL.md` 和配套文件 | 给使用者单独下载和安装 |

以下的「根目录」指第一个包里能直接看到 `README.md` 的目录。

1. **检查公开范围。** 只使用本次的干净发布目录。原稿、扫描件、录音、转写、私密链接、学校或活动名称、真实申请书和个人联系方式全部留在仓库外。也要看文件名、示例、截图、致谢、提交说明和两个附件。`.gitignore` 无法拦住所有误传，也不会清除已有历史。
2. **检查署名。** 在 GitHub 头像 → **Settings → Emails** 启用邮箱隐私，复制自己账号显示的 `noreply` 地址。核对公开用户名和个人资料。如果账号本身就能识别单位，隐藏邮箱仍无法匿名。
3. **决定授权。** 首发包没有 `LICENSE`。公开可见不代表他人有权任意修改和再分发。想开放复用，可先查阅 [GitHub 许可说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)，只给有权授权的内容选许可证。若改动了发布内容，重新打包再附到 Release。
4. **在根目录检查。** 安装 Python 3.9 或以上版本后，打开终端运行下方命令。Windows 也可用 `py -3 scripts/check.py`。如果只使用网页，可在上传后看 Actions 的检查结果。自动检查不能替代人工审读。

```bash
python3 scripts/check.py
```

在 [GitHub 新建仓库](https://github.com/new)，选择自己的账号，名称填 `nsfc-proposal-editor`。建议先选 **Private**，核对完再公开。保持仓库为空，跳过自动添加 README、.gitignore、许可证。已有同名仓库可换一个新名字，并同步修改后面的远程地址。

## A · 用网页上传

1. 打开刚建的空仓库，点 **uploading an existing file**。已有文件的页面入口是 **Add file → Upload files**。
2. 在本地根目录显示隐藏文件。macOS 用 `⌘ + Shift + .`，Windows 资源管理器中勾选「查看 → 显示 → 隐藏的项目」。把**根目录里的内容**拖到网页，保留各子目录。不要把外层文件夹、`dist/` 或 ZIP 一起拖进去。
3. 核对待提交列表，确认 `README.md` 在顶层，技能入口是 `skills/nsfc-proposal-editor/SKILL.md`。特别检查 `VERSION`、`.gitignore` 和 `.github/workflows/check.yml`。浏览器漏掉点开头的文件时，先提交其余文件，再点 **Add file → Create new file**，输入缺失文件的完整相对路径，逐个粘贴原文件内容并提交。YAML 需保留缩进。
4. 填写提交说明，例如 `发布申请书润色技能 v1.0.0`，选择 **Commit changes**。在仓库首页确认能看到 README 正文和目录，进入 `.github/workflows/` 确认 `check.yml` 存在。需要后续本地维护时，用下文的 `git clone` 下载这份带历史的仓库。

## B · 用 Git 首次推送

先安装 [Git](https://git-scm.com/downloads) 2.28 或以上版本，在根目录打开终端。可用 macOS 终端、Linux 终端或 Windows Git Bash。运行 `git rev-parse --show-toplevel` 检查位置。全新目录通常会提示 `not a git repository`。如果已返回路径，先把干净的完整包解压到其他仓库之外，以免混入旧历史。

将下面的昵称、邮箱和 `YOUR-NAME` 替换成自己的公开昵称、刚复制的完整隐私邮箱及 GitHub 用户名。配置只对这个仓库生效。

```bash
git init -b main
git config user.name "你的公开昵称"
git config user.email "你的完整 noreply 地址"
git add .
git status --short
git diff --cached --stat
git diff --cached
```

逐项核对待提交的文件。查看长文件时可按空格翻页、按 `q` 退出。若有私密文件，先暂停，把它移出此目录，重新运行 `git add .` 并检查。确认无误后继续。

```bash
git commit -m "发布申请书润色技能 v1.0.0"
git remote add origin https://github.com/YOUR-NAME/nsfc-proposal-editor.git
git remote -v
git push -u origin main
```

按提示完成 GitHub 授权。HTTPS 可使用 Git Credential Manager 或已授权的 GitHub CLI。不要把密码或令牌写进命令、远程地址或文件。若推送被拒，检查登录账号、仓库写权限和工作流文件更新权限。若远端已有提交，用下文的克隆方式接续历史，避免强制推送。

喜欢图形界面也可以在本地提交后，用 [GitHub Desktop](https://desktop.github.com/) 的 **File → Add local repository** 打开这个 Git 仓库。已有远程地址时用 **Push origin**。只在尚未创建远程仓库时使用 **Publish repository**。

## 仓库简介与标签

可在仓库首页右侧 **About** 齿轮处填写以下简介，便于他人找到项目。

> 面向国家自然科学基金申请人的中文写作辅助技能，支持自写稿润色、科学问题凝练、跨章节证据核对与再投修订。

可选主题标签为 `nsfc`、`grant-writing`、`academic-writing`、`agent-skills`、`chinese`。公开前再检查简介和个人主页是否含不想披露的信息。

## 核对并发布 v1.0.0

1. 到仓库的 **Actions** 查看最近一次提交对应的检查。若没有运行，先核对工作流文件路径、触发分支和仓库的 Actions 设置。若失败，打开日志修复后再发版。
2. 检查 **Code** 中的目录、README 链接、提交记录和公开身份。若发现隐私信息，保持私有，先处理历史及附件。只删最新版本的文件仍能从旧提交找回。若泄露访问令牌，立即在签发服务撤销。准备好后，可在 **Settings → General → Danger Zone → Change repository visibility** 改为 **Public**。
3. 从仓库首页进入 **Releases → Draft a new release** 或 **Create a new release**。在标签选择器输入 `v1.0.0`，创建新标签，目标选择刚通过检查的 `main` 提交。标题可写「v1.0.0 · 国家自然科学基金申请书润色」。根据 [更新记录](../CHANGELOG.md) 描述功能、适用范围和限制。
4. 把表中两个 ZIP 拖入附件区。若修改过内容，按下节的打包命令从相应版本重新生成附件。GitHub 自动生成的 **Source code** 是完整源码快照，使用者安装时优先选择带 `-skill-` 的附件。在说明里附上「安装与使用见仓库 README」。
5. 点击 **Publish release**。用未登录的浏览器打开公开仓库和 Release 页面，试下载并解压技能包，确认只需进入一层 `nsfc-proposal-editor/` 就能看到 `SKILL.md`。分享下载地址时，在仓库主页网址末尾加上 `/releases/latest`，就能指向最新正式版。

## 后续更新与同步

网页首发或换电脑后，在新位置克隆一次。已有正常关联远程的本地仓库可直接进入它。

```bash
git clone https://github.com/YOUR-NAME/nsfc-proposal-editor.git
cd nsfc-proposal-editor
```

新克隆的仓库需要重新核对提交昵称与邮箱。每次改动前执行以下命令。若有未提交的修改，先保存并检查这些修改，再同步。

```bash
git status --short
git switch main
git pull --ff-only
```

按 [维护说明](../CONTRIBUTING.md) 调整规则、示例与测试，同步更新 `VERSION` 和 `CHANGELOG.md`。以下示例将修订版命名为 `v1.0.1`。

```bash
python3 scripts/check.py
git status --short
git diff
git add -p
git diff --cached
git commit -m "修订规则和测试，准备 v1.0.1"
git push
```

`git add -p` 会逐段确认已跟踪文件的变化。若有新增文件，在提交前用 `git add -- 文件相对路径` 逐个加入。若同步提示分支分叉，先保留本地更改，通过单独分支和 Pull Request 合并，避免强制推送。

### 每个新版本重建两个 ZIP

等 Actions 通过后，在本地根目录执行以下命令。确认第一条命令输出为空，再核对第二条显示的提交号与 GitHub 准备发布的提交一致。

```bash
git status --short
git log -1 --oneline
python3 scripts/package.py
```

Windows 可用 `py -3 scripts/package.py`。脚本读取 `VERSION`，先执行检查，再把完整包和技能包写到 `dist/`。只将这两个 ZIP 附到对应的 Release，无须把 `dist/` 提交进仓库。网页维护者可克隆最新版后执行同一命令。

回到发布步骤，使用新标签（例如 `v1.0.1`），选择相同的提交。保留之前的标签和附件，方便使用者追溯与回退。
