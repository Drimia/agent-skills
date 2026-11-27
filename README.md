# agent-skills

个人沉淀与团队共享的通用 Agent Skills 合集，兼容 Claude Code、Codex、Antigravity 等支持 `SKILL.md` 规范的智能体环境。

## 可用技能列表（Available Skills）

| Skill 名称 | 目录路径 | 功能简介 |
|---|---|---|
| [`language-purify`](./skills/language-purify/) | `skills/language-purify` | 面向中英文模型回复与长文交付物的可读性精修与坏表达特征过滤：覆盖**防御性表达、语言规范、交互风格、交付物质量** 7 大正交维度（共 69 个中文标签 + 60 个英文标签），并过滤可见正文中的长破折号（`——` / `—`）、感叹号（`！` / `!`）与动作播报口癖，内置零依赖复核脚本 `audit_rewrite.py`。 |

## 安装与使用方式

### 方式一：只安装单个指定 Skill

- **使用 `npx skills` CLI**：
  ```bash
  npx skills add Drimia/agent-skills --skill language-purify
  ```
- **使用 Codex `skill-installer`**：
  ```bash
  python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
    --repo Drimia/agent-skills \
    --path skills/language-purify
  ```

### 方式二：克隆仓库并软链接到本地 Agent 目录

```bash
git clone https://github.com/Drimia/agent-skills.git
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s "$(pwd)/agent-skills/skills/language-purify" ~/.agents/skills/language-purify
ln -s "$(pwd)/agent-skills/skills/language-purify" ~/.claude/skills/language-purify
```

### 运行确定性改写复核脚本

```bash
python3 skills/language-purify/scripts/audit_rewrite.py \
  --input rewritten.md \
  --before original.md
```
