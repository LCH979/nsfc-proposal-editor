"""先核查公开文件，再发布仓库包和可单独安装的技能包。"""

import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZIP_DEFLATED, ZipFile, ZipInfo

sys.dont_write_bytecode = True
from check import NAME, ROOT, SKILL, check


def write_zip(path, files):
    # 只使用校验过的内存快照，固定文件顺序、时间与权限。
    with ZipFile(path, "w") as archive:
        for name, data in files.items():
            info = ZipInfo(f"{NAME}/{name}")
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)
    with ZipFile(path) as archive:
        if archive.namelist() != [f"{NAME}/{name}" for name in files]:
            raise ValueError(f"{path.name} 文件清单不一致")
        for name, data in files.items():
            if archive.read(f"{NAME}/{name}") != data:
                raise ValueError(f"{path.name} 文件内容不一致 {name}")


def main():
    version, files = check()
    skill = {k[len(SKILL):]: v for k, v in files.items() if k.startswith(SKILL)}
    bundles = {
        f"{NAME}-v{version}.zip": files,
        f"{NAME}-skill-v{version}.zip": skill,
    }
    out = ROOT / "dist"
    if out.is_symlink() or any((out / filename).is_symlink() for filename in bundles):
        raise ValueError("输出路径含符号链接，已停止打包")
    out.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=out) as tmp:
        for filename, content in bundles.items():
            write_zip(Path(tmp) / filename, content)
        for filename in bundles:
            (Path(tmp) / filename).replace(out / filename)
            print(f"已生成并读回验证  dist/{filename}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, BadZipFile) as error:
        raise SystemExit(str(error))
