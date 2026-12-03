# Batch Rename Tool｜Python 批量重命名：先预览，再确认修改

一个只用 Python 标准库的 Windows 批量重命名脚本。默认只预览不改文件，确认后还要输入大写 `YES` 才会执行；目标文件名已存在时直接报错，一个文件都不改。

原文见 CSDN：《用 AI 写 Python 批量重命名工具：先预览，再确认修改》，https://blog.csdn.net/DuchuanAi/article/details/170249696

## 它做什么

- 只处理指定文件夹**第一层**的普通 `.txt` 文件，跳过符号链接
- 按文件名**不区分大小写**的字典序编号，重命名为 `note_001.txt`、`note_002.txt`……
- 子文件夹和非 `.txt` 文件一律不动

示例文件夹：

```
notes/
├── a.txt
├── b.txt
├── keep.csv
└── sub/
    └── child.txt
```

## 环境要求

- Windows（脚本会检查 `os.name`，非 Windows 直接拒绝）
- Python 3.10 或更新版本
- 无需第三方库，只用标准库 `argparse`、`os`、`pathlib`

## 用法

```powershell
# 1. 先预览：只打印计划，不改任何文件
python .\rename_files.py "D:\demo\notes"

# 2. 确认执行：重新扫描并显示计划，输入大写 YES 后才执行
python .\rename_files.py "D:\demo\notes" --apply
```

预览输出：

```
a.txt -> note_001.txt
b.txt -> note_002.txt
Preview only. Add --apply to enable confirmation.
```

执行时：

```
Type YES to execute this plan:
```

只有输入大写 `YES` 才会执行，直接回车或输入其他内容都会取消。

## 安全规则

- **先预览**：不加 `--apply` 时只生成并打印计划，不调用重命名。
- **再确认**：加 `--apply` 后仍需输入大写 `YES`。
- **冲突先报错**：生成计划时预检全部目标文件名，只要有一个目标已存在（哪怕是另一个源文件），就报错退出，**一个文件都不改**。
- **中途失败不回滚**：执行中途出错会报告已完成的数量，并明确提示已完成的部分不会回滚。
- **无改动时直接退出**：文件夹里没有需要改的文件时打印 `No changes needed.`。

## 试一试

仓库里自带 `demo/notes/` 示例文件夹（`a.txt`、`b.txt`、`keep.csv`、`sub/child.txt`），复制一份出来再跑：

```powershell
python .\rename_files.py ".\demo\notes"
```

先在副本上试，确认输出符合预期再对真文件夹用 `--apply`。

## 验证情况

- 原文作者在 Windows、Python 3.12.14 环境完成文末列出的测试。
- 核心逻辑（`make_plan`：编号、冲突预检、无改动、大小写排序、符号链接跳过）已于 2026-12-03 在本地逐项验证通过；完整流程里的 Windows 检查与 `YES` 确认入口在 Linux 上无法直接运行，以原文的 Windows 实测为准。

## 文件

```
rename_files.py    主脚本（64 行，标准库）
demo/notes/        示例文件夹（a.txt、b.txt、keep.csv、sub/child.txt）
```

## License

MIT
