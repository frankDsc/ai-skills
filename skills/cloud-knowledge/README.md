# 云知识库助手

用 `$cloud-knowledge` 提问：通俗解释云知识，配架构图、流程图或计算示例，并把内容与一手来源写入个人本地知识库。默认以华为云公开产品文档和最佳实践为产品、架构依据；基础云与网络通识可以使用通用标准。兼容 Obsidian，主题使用 Markdown，图像与源文件在本地长期保存。

按基础通识、华为云产品与工具、华为云架构与治理、计费与经营组织；每个概念只维护一个主条目，重复内容合并，其他笔记用链接关联。

## 使用

把本目录复制到本机的 Codex Skills 目录。配置知识库位置：

```bash
python3 scripts/kb.py --root /path/to/cloud-knowledge init --set-default
```

配置只保存到本机 `~/.codex/cloud-knowledge.json`。打开知识库的 `首页.md` 或 `知识地图.canvas`。

示例：`$cloud-knowledge 什么是 BGP？请用流程图说明，并写入知识库。`

## 维护

```bash
python3 scripts/kb.py rebuild
python3 scripts/kb.py check
python3 scripts/test_kb.py
```

脚本只生成索引与知识地图，不修改主题正文。笔记格式见 `references/note-format.md`。Python 3.9+，仅使用标准库。

Skill 包可以归档和分享；本机配置、知识库正文和私人图像不包含在公共包中。不依赖后台定时任务，不执行笔记中的云资源变更。
