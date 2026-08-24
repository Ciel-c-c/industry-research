# Industry Research Skill

一个面向 Codex / Agent Skills 兼容运行时的行业研究技能。输入行业名称即可启动，默认输出决策导向的 Standard 行研；也支持 Quick 和 Deep。

## 安装

将整个 `industry-research` 文件夹复制到个人技能目录：

- Codex：`$CODEX_HOME/skills/industry-research`；若未设置 `CODEX_HOME`，使用 `~/.codex/skills/industry-research`
- 通用 Agent Skills：复制到运行时约定的 skills 目录，并确保 `SKILL.md` 位于目录根部

重启或刷新技能列表后调用：

```text
使用 $industry-research 研究中国人形机器人行业。
```

也可以只说：

```text
帮我了解商业航天行业。
```

## 输入示例

```text
研究全球宠物食品，Standard 模式，战略视角，重点关注利润池和未来三年格局变化。
```

```text
对东南亚数据中心做 Quick 行研，给出市场规模区间、主要玩家、资本周期风险和继续研究清单。
```

```text
Deep 研究欧洲长时储能。重建 bottom-up 市场规模，对主流增长观点做反共识检查，并列出可证伪指标。
```

## 目录

```text
industry-research/
├── SKILL.md
├── README.md
├── agents/openai.yaml
├── references/source-ranking.md
├── templates/industry-report.md
└── evals/quick-cases.md
```

`SKILL.md` 是运行入口；来源判断细则、报告骨架和行为评测分别按需加载。此技能不内置或强制绑定某个搜索服务，运行时应使用可用的网页、数据库或企业资料工具。

## 设计边界

输出用于研究与决策准备，不替代受监管的投资、法律或医疗意见。对实时数据、高风险决策和关键数字，应使用当期一手材料复核。公开 GitHub 的研究技能仅作为问题域启发；本目录的结构、措辞与研究协议均重新组织编写。

## 评测

静态校验可使用 Agent Skill 官方/运行时校验器。行为评测场景见 `evals/quick-cases.md`；每次修改工作流后，应在新上下文中重跑，并保存报告与评分依据。


