---
name: cloud-knowledge
description: "Explain cloud concepts in plain Chinese, create helpful architecture or process visuals, and save or update the user's local cloud knowledge base. Use when the user invokes cloud-knowledge, says 使用云知识库助手, or asks to learn and record cloud knowledge. Covers governance, IAM, networking, DNS, IaC, reliability, security, and cloud costs; do not silently archive unrelated chats."
---

# 云知识库助手

把一次云知识问答变成可持续维护的学习笔记：先回答问题，再把解释、场景、来源和可视化写入已配置的知识库。默认中文，沿用用户已选云厂商；没有厂商上下文时保持中立。

## 找到知识库

- 读取 `~/.codex/cloud-knowledge.json` 的 `knowledge_base` 路径；用户本次指定的路径优先。配置文件是本机设置，不属于 Skill 公共包。
- 先读目标根目录的 `AGENTS.md`、`首页.md`，再用 `rg` 搜索 `topics/` 中的标题、别名和关联主题。更新现有条目，避免同一概念重复建页；比较问题通常补进相关原笔记。
- 未配置时，先查看当前工作区是否已有知识库；无法确定位置再问。首次建立运行 `python3 scripts/kb.py --root <目标目录> init`。设置默认路径需要显式运行同一命令并加 `--set-default`。

## 讲清楚，再归档

1. 用一句话说明它是什么，再给贴切的类比和实际云场景。新缩写首次展开；明确它与邻近概念的区别。
2. 对区域支持、产品能力、价格、配额、软件行为等可能变化的结论核对官方一手资料。标出核对日期、材料更新时间和站点；历史资料只能证明当时披露的内容。区分已确认事实、示例和架构建议。不要把“未找到披露”写成“不支持”。
3. 每篇新笔记至少包含一种有助理解的可视化。架构、关系、路径、生命周期优先用图；小概念可用 Mermaid；费用用计算示例和对比表。不要为了配图添加无关组件。架构图技能可用时复用它，使用准确的云产品图标和清晰边界。
4. 图和源文件存到知识库的 `assets/<主题>/`，笔记使用相对路径。聊天临时图片要复制到这里；保留 SVG / Mermaid 等可修改源。检查图中流程、权限和地域含义；渲染并检查实际成图，不能只检查语法。
5. 按 [笔记格式](references/note-format.md) 新增或更新 `topics/<稳定英文短名>.md`。保留用户笔记、已验证内容和有价值的旧来源；过时结论加日期说明。架构方案说明必要假设、关键取舍和验证方法；单一概念不必硬套完整架构检查表。
6. 运行 `python3 scripts/kb.py rebuild` 和 `python3 scripts/kb.py check`，需要时传 `--root`。只有首页和知识地图属于生成文件；脚本不得改写主题正文。修复新增的断链、丢图和元数据问题。
7. 回答用户时先解释本次知识，再附本地笔记的绝对路径链接，简短说明已新增或更新。写入失败就如实报告，不能声称已归档。

## 授权与内容边界

- 用户调用本 Skill 学习并归档时，已授权写入配置的本地知识库，不重复请求确认。普通问答不因碰到云关键词就自动归档；明确说“这次不记录”则只回答。
- 不保存凭证、验证码、个人身份资料、客户内部信息、生产资源标识或原始完整聊天。需要例子时用合成数据。
- 不因归档笔记而创建、变更或删除真实云资源；笔记中的命令和 Terraform 示例不能自动执行。
- 知识库内容留在用户选择的位置。用户明确要求之前，不上传到公共仓库、Notion 或其他远端。Skill 源码的归档与私人知识内容分开处理。
- 不创建后台定时任务；归档发生在 Skill 被调用的当前问答中。
