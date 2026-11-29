---
name: create-skills
disable-model-invocation: true
description: 创建或优化 agent skill：准入评估、触发设计、最小骨架与盲测验证。
---

# 创建与优化 Skill

优化已有 skill 直接从「触发描述」开始。

- 准入条件：三条全满足才新建：模型默认做不到、有固定重复流程、跨会话复用
- 触发方式：自动触发靠 `description`；人工触发设 `disable-model-invocation: true`
- 触发描述：
  - 自动触发：3 到 8 字概念锚点 + `当用户要求…、提到…时使用。`（每场景一词）
  - 人工触发：一句话概括职责，不写「当…时使用」
  - 路径、格式与正文清单不进 `description`
- 语言风格：直白易懂，主动语态，操作用祈使句，禁止生造词
- 正向表达：直接写目标行为；硬底线才用禁令，并紧跟正向做法
- 完成条件：步骤型 skill 每步末尾写清可核验的完成条件
- 术语指代：高频复杂流程用现成工程术语（如 TDD、Tracer Bullet），不重复解释
- 写死与留白：写死安全边界、验证标准、个人硬规则与最小输出骨架，其余留白
- 确定性优先：能用脚本检查的放进 `scripts/`，不靠正文口头提醒
- 去重与瘦身：不重复搬运 `AGENTS.md`、其他 skill 或仓库自带事实；单文件超 200 行拆进 `references/`；删掉后效果不变的句子整句删

## 验证

1. 跑自动校验：`uv run python scripts/validate_skills.py <skills根目录>`
2. 新会话盲测：1 条正例验触发，1 条近义反例验不误触发
