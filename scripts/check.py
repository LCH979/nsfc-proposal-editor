"""离线检查公开文件。仅下列清单中的文件进入发行包。"""

import os
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).absolute().parent.parent
NAME = "nsfc-proposal-editor"
SKILL = f"skills/{NAME}/"
PUBLIC = (
    "README.md", "VERSION", "CHANGELOG.md", "CONTRIBUTING.md", ".gitignore",
    ".github/workflows/check.yml", "docs/publishing.md", "docs/method.md",
    "docs/quickstart.md", "tests/cases.md", "scripts/check.py", "scripts/package.py",
)
SKILL_FILES = (
    "SKILL.md", "agents/openai.yaml", "references/policy.md",
    "references/sections.md", "references/disciplines.md",
    "references/revision.md", "assets/worksheets.md",
)

# 这些模式只提示风险，不回显命中内容。另可在本地用 NSFC_PRIVATE_TERMS 指定禁词。
SENSITIVE = re.compile(
    r"[\w.+-]+@[\w.-]+\.[a-z]{2,}\b|(?<!\d)1[3-9]\d{9}(?!\d)"
    r"|(?<!\d)\d{6}(?:19|20)\d{9}[\dx](?!\d)"
    r"|https?://r\.qq\.com/|file_[0-9a-f]{24,}|(?:share_token|access_token|api_key)="
    r"|(?:gh[pousr]_|github_pat_|sk-)[\w-]{20,}|BEGIN [A-Z ]*PRIVATE KEY",
    re.IGNORECASE,
)


def read_public():
    names = list(PUBLIC) + [SKILL + name for name in SKILL_FILES]
    if (ROOT / "LICENSE").exists() or (ROOT / "LICENSE").is_symlink():
        names.append("LICENSE")
    files = {}
    for name in sorted(names):
        path = ROOT
        for part in name.split("/"):
            if part in ("", ".", "..") or "\\" in part or ":" in part:
                raise ValueError(f"不安全的清单路径 {name}")
            path = path / part
            if path.is_symlink():
                raise ValueError(f"禁止通过符号链接打包 {name}")
        if not path.is_file():
            raise ValueError(f"缺少公开文件 {name}")
        files[name] = path.read_bytes()
    return files


def check_links(name, text, files):
    # 仅检查常用 Markdown 行内链接和引用定义，忽略代码示例及页内锚点。
    text = re.sub(r"(?ms)^ *(```|~~~).*?^ *\1[ \t]*$|`[^`\n]*`", "", text)
    links = re.findall(r"(?:\]\(\s*|^\s*\[[^\]]+\]:\s*)<?([^\s)>]+)", text, re.M)
    for link in links:
        if re.match(r"^(?:https?://|mailto:|#)", link, re.I):
            continue
        path = unquote(re.split("[?#]", link)[0])
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
        valid = dest in files or any(k.startswith(dest + "/") for k in files)
        if not valid or (name.startswith(SKILL) and not (dest + "/").startswith(SKILL)):
            raise ValueError(f"{name} 中链接缺失或超出发行包范围 {link}")


def check():
    files = read_public()
    terms = [s.strip() for s in os.getenv("NSFC_PRIVATE_TERMS", "").split("|") if s.strip()]
    texts = {}
    for name, data in files.items():
        text = texts[name] = data.decode("utf-8").replace("\r\n", "\n")
        if not text.strip():
            raise ValueError(f"文件为空 {name}")
        for line_no, line in enumerate(text.splitlines(), 1):
            if SENSITIVE.search(line) or any(term in line for term in terms):
                raise ValueError(f"{name} 第 {line_no} 行疑似含敏感信息，请人工检查")
    for name, text in texts.items():
        if name.endswith(".md"):
            check_links(name, text, files)

    version = texts["VERSION"].removesuffix("\n")
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", version):
        raise ValueError("VERSION 需为单行 主版本.次版本.修订号")
    if not re.search(rf"^## {re.escape(version)}(?:[ \t]|$)", texts["CHANGELOG.md"], re.M):
        raise ValueError("CHANGELOG.md 缺少当前版本的二级标题")

    # 本仓库约定只用两个单行字段，以免运行检查时依赖额外的 YAML 库。
    doc = texts[SKILL + "SKILL.md"]
    header = re.match(r"---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n", doc)
    if not header or header[1] != NAME or not doc[header.end():].strip():
        raise ValueError("请检查 SKILL.md 的 name、description、目录名及正文")
    desc = header[2].strip()
    if not 1 <= len(desc) <= 1024 or re.search(r"[<>]|:(?:\s|$)| #|^[#&*!|@{}\[\]]", desc):
        raise ValueError("请使用 1 至 1024 字符的单行纯文本 description")
    print(f"通过检查  v{version}  公开文件 {len(files)} 个  技能文件 {len(SKILL_FILES)} 个")
    return version, files


if __name__ == "__main__":
    try:
        check()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
