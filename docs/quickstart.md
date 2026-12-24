# 安装与第一次精修

## 1　安装到 Codex

**不需要运行 Python，也不需要 GitHub 账号。** 单独解压名称中带 `-skill-` 的 ZIP。若下载的是完整仓库，只取其中的 `skills/nsfc-proposal-editor/`。复制整个技能文件夹，不要只复制入口。

```text
nsfc-proposal-editor/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── worksheets.md
└── references/
    ├── disciplines.md
    ├── policy.md
    ├── revision.md
    └── sections.md
```

按 [Codex 的技能发现规则](https://developers.openai.com/codex/skills/)，选一个位置即可。

| 适用范围 | 复制后应当能打开的入口 |
| --- | --- |
| 仅当前项目 | `项目目录/.agents/skills/nsfc-proposal-editor/SKILL.md` |
| macOS 或 Linux 的当前用户 | `~/.agents/skills/nsfc-proposal-editor/SKILL.md` |
| Windows 原生环境的当前用户 | `%USERPROFILE%\.agents\skills\nsfc-proposal-editor\SKILL.md` |

若目录不存在就创建。使用 WSL、远程主机或云工作区时，放在**实际运行 Codex 的环境**内。用户级位置适合经常切换项目的人。已有同名技能时，先备份到扫描路径以外，避免旧文件混入。没有必要为写作把自己的申请书和公开仓库放在同一个项目里。

**可选命令**　在解压后能看见 `nsfc-proposal-editor` 文件夹的目录执行。Windows 用户如果解压后出现双层同名目录，先进入外层。只针对首次安装。以下命令先检查入口，已有目标就停止。

macOS、Linux 或 WSL 终端

```bash
src=nsfc-proposal-editor
dest="$HOME/.agents/skills/$src"
if [ -f "$src/SKILL.md" ] && [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
  mkdir -p "$HOME/.agents/skills" && cp -R "$src" "$dest"
else
  echo "请检查当前目录是否正确，或目标位置是否已有同名技能"
fi
```

Windows PowerShell

```powershell
$source = ".\nsfc-proposal-editor"
$base = Join-Path $HOME ".agents\skills"
$dest = Join-Path $base "nsfc-proposal-editor"
if ((Test-Path "$source\SKILL.md" -PathType Leaf) -and !(Test-Path $dest)) {
    New-Item -ItemType Directory -Path $base -Force | Out-Null
    Copy-Item -LiteralPath $source -Destination $dest -Recurse
} else {
    Write-Output "请检查当前目录是否正确，或目标位置是否已有同名技能"
}
```

在 Codex CLI 或 IDE 中键入 `$` 选择技能，也可在 CLI 用 `/skills` 查找。如果没有出现，检查文件名大小写、有无双层目录、项目位置和重复副本，再重启客户端。若使用支持导入自定义技能的其他客户端，按其界面要求导入独立技能包。普通聊天附件不会自动变成已安装的技能。

**更新与回退**　保留旧版 ZIP 及版本号。关闭使用该技能的会话，将当前目录整体移出技能搜索路径，再复制新版并开新会话试用。回退时同理。卸载时移出该目录即可。运行技能不需要仓库里的打包脚本。

## 2　用虚构片段试一次

在新会话粘贴下面整段。无需拿真实申请书做安装测试。

```text
$nsfc-proposal-editor
这是我在写的国自然片段。先指出最影响可信度的一处，再按优先顺序给局部修改建议。
题目　传感器读数漂移的跨型号预测
摘要　前期已完成三种型号的独立验证，拟揭示漂移的普遍机理。
方案　目前只有甲型设备记录。同一台设备每天采集多次，将记录随机划入训练集与测试集。
条件　乙、丙型的数据授权正在申请。
```

### 合格的回答大致会这样处理

**先确认验证到底完成到了哪一步。** 摘要把三种型号写成已验证，条件部分却显示两种型号的授权尚在申请。两处可能涉及不同批次、来源或时间，先查记录。若已有另一批获准的独立验证数据，应区分那批数据与本次申请中的数据。若三型号验证尚未完成，应撤回完成式表述，并同步核对中英文摘要及研究基础。

| 优先处理 | 原稿证据 | 要改的地方 | 怎样算改好 |
| --- | --- | --- | --- |
| 评估对象 | 只有甲型记录，却主张跨型号 | 核实能否用未参与训练调参的其他型号做评估。若不能，收窄结论并调整题目 | 读者能看出测试覆盖哪些型号及哪些数据未参与建模 |
| 划分单位 | 同一台设备反复采集，按记录随机划分 | 检查同一设备的记录会不会横跨训练与测试。按预测新设备或未来时间的实际目标检查隔离方式 | 能区分设备内预测、新设备预测与跨型号预测 |
| 主张强度 | 从预测能力跳到普遍机理 | 若核心是预测，去掉无证据的机制外推。若确需解释机理，说明如何区分不同解释 | 模型表现与机理证据各有来源 |

**可先改的一句**　“目前只有甲型设备记录”可改为“现有记录仅来自甲型设备”。这一句限定的是型号，不能据此写成“仅来自一台设备”。原文也未交代独立设备总数，不要把多次读数直接当作多台设备。

**下一轮**　请作者补充可披露的验证数据来源、独立设备数和预测目标。对照[任务工作表](../skills/nsfc-proposal-editor/assets/worksheets.md)复查摘要、题目、方案与条件。示范中没有把待授权数据写成已取得，也没有许诺任何预测精度。

## 3　真实使用时选一种问法

只提供获准使用且已脱敏的必要片段。先了解所在单位与目标年度对 AI 使用的要求，按实际情况自行复核、声明和标识。无需每次都填长问卷。

**只改语言**

```text
$nsfc-proposal-editor 只润色下面两段。按“原句短引、改法、理由”输出。
保留全部数字、引文、研究条件和不确定性。已清楚的句子请跳过。
```

**判断立项依据有没有推出科学问题**

```text
$nsfc-proposal-editor 先读我的立项依据和目标。用一句话复述尚未解决的问题，
再指出哪一段从已有证据跳到了结论。把需要补的文献证据说具体，不生成引文。
```

**理论项目**

```text
$nsfc-proposal-editor 请查命题、前提和技术路线是否一致。分别标出已证明、
拟证明、仅有算例支持的部分。不要因缺少实验对照扣分。
```

**全稿与图表**

```text
$nsfc-proposal-editor 这是我的自写稿。请做两轮阅读，先说最影响判断的三处。
再逐项核对目标、任务、方法、判据、研究基础、年度和成果。
对未见的图表和附件写明无法核实，不要代为补齐。
```

**中英文摘要**

```text
$nsfc-proposal-editor 请逐句对齐我写的中英文摘要。只列会改变科学含义的差异，
再指出术语、时态和语法问题。中文也有疑点时不要擅自认定哪一版正确。
```

**再投或版本比较**

```text
$nsfc-proposal-editor 这是本人项目的脱敏反馈、旧段落和修改稿。
每条意见标已解决、部分解决、仍待补证或无法核对，并附原文位置。
请查是否出现新的矛盾，特别是题目和摘要是否仍然承诺旧目标。
```

长稿分批时，给段落或图表稳定编号。最后一批请它汇总已读范围和未核事项。每轮由作者保存修改和核查记录，换会话时仅传必要片段。
