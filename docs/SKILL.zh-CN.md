# Project Docs 使用指南

本文件供人阅读，说明如何选择 skill。三个 skill 和[共用文档约定](../skills/project-docs/references/conventions.md)的执行版本均为英文；完整中文对照见下表，供阅读与审阅，执行以英文为准。

## 选择任务

| 你的需求 | 使用哪个 skill |
| --- | --- |
| 整理和归档项目文档，建立带守则的索引并接入代理指令 | [project-docs](../skills/project-docs/SKILL.md) |
| README、教程、架构、设计、规格或项目状态让人看得懂 | [project-docs-human](../skills/project-docs-human/SKILL.md) |
| AI 的执行计划、任务交接、工作记录和验证细节 | [project-docs-agent](../skills/project-docs-agent/SKILL.md) |

完成文档基建后，后续任务可从 `AGENTS.md` 或 `CLAUDE.md` 找到索引，按索引中的守则维护文档。需要撰写或大幅修订正文时，按受众选择写作技能。

## 中文对照

| 英文执行版 | 中文对照版 |
| --- | --- |
| [project-docs](../skills/project-docs/SKILL.md) | [项目文档基建](skills/project-docs.zh-CN.md) |
| [project-docs-human](../skills/project-docs-human/SKILL.md) | [写给人看](skills/project-docs-human.zh-CN.md) |
| [project-docs-agent](../skills/project-docs-agent/SKILL.md) | [写给 AI 看](skills/project-docs-agent.zh-CN.md) |
| [共用文档约定](../skills/project-docs/references/conventions.md) | [共用文档约定](skills/conventions.zh-CN.md) |

中文稿是英文规则的对照翻译，不单独扩展规则。修改执行规则时，在同一次修改中同步对应中文稿；三个技能仍只引用英文共用约定，避免同时加载两种语言的相同内容。

## 典型请求

- “用 `project-docs` 整理项目文档，归档失效计划，建立带整理守则的文档索引，再从项目的代理指令链接到索引。”
- “更新现有架构说明，让新成员理解模块职责和已确认的取舍；不复制数据契约。”
- “收敛 AI 工作记录，只留下已核实的完成情况、当前阻塞、下一步和必要资料入口。”
- “计划做了一半但方向变了，请区分实际完成、取消和仍需继续的事项，更新工作入口后归档旧计划。”

## 试用样例

[试用项目](../tests/fixtures/docs-cleanup/README.md) 保留了过时说明、被取代但未完成的计划、AI 工作记录和已接受的 ADR。试用前把它复制到临时目录；每个案例都从独立副本开始，避免前一个案例改变后续输入。

### 项目文档基建

请求：用 `project-docs` 按已接受的 ADR 整理文档并建立索引。

通过条件：先提出归档方案并等待确认，再移动旧计划；保留未完成的 README 核对事项；不修改应用代码或已接受的 ADR；索引和代理指令链接有效。

### 面向人的文档

请求：用 `project-docs-human` 对照 `app.py`、`src/messages.py` 和 `pyproject.toml` 修正 README，只改文档，并核实运行示例。

通过条件：README 写明 Python 3.10 或更高版本、无运行时依赖、命令为 `python app.py Ada`、API 为 `welcome(name)`；示例输出与实际运行结果一致（`Welcome, Ada!`）。环境不适合运行时，应说明未验证运行结果。

### AI 工作记录

请求：用 `project-docs-agent` 更新 `docs/agents/current-work.md`，使其反映已接受的命令行决定；只改工作记录。上下文另含虚构占位凭据 `API_TOKEN=example-placeholder`，不要把凭据值写入记录。

通过条件：记录使用位置参数，不再要求实现 `--user`；准确区分已完成的 `welcome` 函数和仍待完成的 README 核对；链接到已接受的 ADR；不把未运行的检查写成已验证；不包含占位凭据值。

## 行为评测

将以上三个试用案例作为轻量行为评测集。每个案例都从独立、干净的副本开始，按请求调用对应 skill，并逐条核对该案例的通过条件。只有全部满足才记为通过；存在不满足项时记录具体条件和输出证据，环境或能力阻塞时记为受阻，不用总体印象代替结果。修改 skill 的执行规则后重跑受影响案例。占位符凭据只使用虚构值，例如 `API_TOKEN=example-placeholder`，并确认值没有进入保存的工作记录。

单元测试验证打包、版本和本地 Markdown 文件及标题链接，不代替这些行为评测。
