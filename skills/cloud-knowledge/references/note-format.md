# 笔记约定

目录：`topics/` 放主题笔记，`assets/<slug>/` 放图片及绘图源。`首页.md` 与 `知识地图.canvas` 由索引脚本生成。用户手写的长期导读放 `使用说明.md`。

每篇使用以下 frontmatter。值采用 JSON 字面量（也是合法 YAML），便于只用 Python 标准库读写；不要使用 YAML 多行值。

```yaml
---
title: "Terraform：把架构变成可执行配置"
summary: "描述目标资源，再预览和执行变更。"
category: "02 华为云产品与工具"
order: 40
aliases: ["Terraform", "IaC", "基础设施即代码"]
tags: ["云架构", "自动化"]
updated: "2026-12-11"
verified: "2026-12-11"
related: ["landing-zone"]
sources: ["https://support.huaweicloud.com/intl/zh-cn/bestpractice-cce/cce_bestpractice_100719.html"]
---
```

- `verified` 是事实实际被核对的日期，不是文件写入日期。仅整理旧问答时保留原核对日期，并注明没有重新核对的时效性结论；新问题按当前日期核对。
- `related` 放同库已存在主题的文件名，不含 `.md`；正文也加有意义的相对链接，让 Obsidian 能显示反向链接。
- 分类沿用“01 基础通识”“02 华为云产品与工具”“03 华为云架构与治理”“04 计费与经营”；`order` 是可选整数，用于分类内的学习顺序。按学习目标扩展，避免一类里混放无关主题。
- 基础通识可使用 RFC 等标准；华为云产品与架构使用华为云公开文档。一个概念只有一个主条目，跨主题引用用短说明与链接，不重复定义或复制同一流程。

正文围绕学习目标组织，通常包含：一句话理解、可视化、工作原理、具体例子、相关概念对比、常见误区、适用边界、相关笔记和带日期的官方来源。避免机械重复标题和冗长术语。

图片示例：`![Terraform 部署流程](../assets/terraform/workflow.png)`。同时提供 SVG 源链接。Mermaid 可直接使用 fenced `mermaid` 代码块；在 Obsidian 阅读视图查看。

来源尽量直接链接到支持该结论的官方页面。产品支持、区域清单和价格用独立句子记录出处和材料日期；示例金额、Region、IP 要说明仅作示例。

数学计算注明收入/成本的税口径、服务期间、假设和分母；无法核实内部指标时只解释通用原理，不能冒充内部考核规则。
