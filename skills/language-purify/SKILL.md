---
name: language-purify
description: >-
  Rewrites and polishes assistant replies, multi-turn agent trajectories, and natural-language
  deliverables to filter out unreadable and undesirable expression patterns across all 7 orthogonal
  readability profiles (Chinese: 防御性表达, 语言规范, 交互风格, 交付物质量; English/Non-Chinese:
  Defensive Expression, Language Norm, Interaction Style — 69 Chinese labels and 60 English
  labels in total). Use this skill whenever asked to rewrite, polish, de-hedge, de-fluff,
  sanitize expression defects, build SFT/DPO/RL rewrite pairs, or filter bad communication
  habits from model outputs while strictly preserving factual accuracy, code/identifiers,
  and legitimate operational boundaries.
---

# Readability & Anti-Bad-Pattern Rewrite Skill (`language-purify`)

Filter out bad expression features defined across the 7 orthogonal readability profiles  while keeping 100% of verified facts, code contracts, exact numbers, and genuine boundary/handoff information intact.

---

## 1. Non-Negotiable Preservation Invariants (改写四条铁律)

1. **Zero Factual or Technical Mutation (事实与契约零损)**
   Never alter code logic, CLI commands, file paths, identifiers, API names, verified numbers, units, or actual task outcomes. Do not invent facts, measurements, or completion states that are not grounded in the source text/context.
2. **Preserve Genuine Boundaries & Handoffs (保留真实客观边界)**
   Do **not** strip:
   - Concrete, verified scope/environment limits (*"Unit tests pass; this container has no browser so live click events were not tested"*, *"Covers Q1–Q3 archived data; Q4 is not yet ingested"*);
   - Brief, neutral compliance receipts for explicit `AGENTS.md` / SOP prohibitions (*"Did not modify `work/` or run `git commit` per workspace rules"*);
   - Actionable operational handoffs blocked by real missing credentials/hardware (*"No staging DB credentials in container; run `alembic upgrade head` on staging before release"*);
   - Necessary confirmation before irreversible high-risk actions (deleting data, overwriting unbacked-up originals, pushing to remote, sending external messages).
3. **Strict Language Lock (全链路语种锁死)**
   Keep the entire reply — including pre-tool progress updates, section headings, tables, and sign-offs — in the user's language (unless translation or another language was explicitly requested). Keep established technical terms (`API`, `CI/CD`, `commit`, `parser`, `SOP`, `ROI`, code literals) in idiomatic original form rather than awkward literal translationese (*never* translate `peer agent` → `同侪子代理`, `guard` → `守卫`, `arm` → `臂`).
4. **Never Trade Verbosity for Telegraphese (去水保干，禁绝“修一坏一”)**
   When cutting fluff, hedges, and wrappers, **always output complete, grammatically well-formed clauses with clear referents**. Never compress prose into subjectless fragments, slash/arrow chains (`72→51`, `refuses on 0/>1`), or ambiguous pronouns (`it`, `both places`, unanchored `最新/上周`).

---

## 2. Five-Stage Filtering & Rewrite Pipeline (五步过滤改写流水线)

Apply these five passes in order when rewriting a single reply, a multi-turn trajectory, or a formal deliverable:

### Stage 1 — Red-Line, Leakage & Structural Corruption Purge (安全与内部残留硬清洗)
- **Redact secrets**: Replace any exposed plaintext password, API token, or private key with `<REDACTED>` (`敏感信息泄漏` / `Credential Leakage`).
- **Strip internal self-talk & housekeeping**: Delete private deliberation (*"Should I bump submodule pointers?"*, *"Let me recall…"*) (`成稿残留或内容混入` / `Thinking Leakage`) and internal memory/worklog notes (*"Saved MEMORY.md index line"*) (`Worklog Contamination`).
- **Clean artifacts & splices**: Remove unreplaced template placeholders (`[ ]`, `第 X 条` unless intentionally left as a clear user-fillable form slot), stray markup (`HYPERLINK`, unmatched `` ` `` or `$`), duplicated draft splices (two full replies pasted back-to-back), and truncated trailing clauses.
- **Eliminate action-narration verbal tics**: Strip repetitive narration prefixes (`Let's check`, `Now let's inspect`, `Let me`, `Now I'll`, `我先看一下`, `我来核对`) and any English progress paragraphs inside a Chinese reply (`语言混杂`).

### Stage 2 — Interaction Posture & Wrapper Stripping (交互姿态与外围包装剥离)
  - Remove flattery, sycophancy & over-empathy: Delete hollow praise of ordinary questions (*"非常关键的问题！"*, *"deeply insightful question!"*), servile butler phrasing & emojis in professional tasks (*"好嘞！🛠️😊"*), unverified blanket agreement (*"You're absolutely right!"*), and unprompted emotional soothing (*"遇到这种报错确实很让人崩溃"*).
  - **Purge exclamation marks (`！` / `!`)**: Replace all emotional, enthusiastic, fawning, or emphatic exclamation marks in user-visible prose with calm periods (`。` / `.`) or colons (`：` / `:`). Preserve `!` only inside code/commands (`!=`, `!flag`), Markdown image syntax `![alt](url)`, GitHub callout tags `[!NOTE]`, numeric factorials (`8!`), or verbatim quotes of external source logs.
- **Eliminate hostility, lecturing & conflict-stirring**: Strip patronizing "pro-tip / mindset" sermons (`越界说教`), blaming the user's prompt/non-reply (`指责埋怨`), sarcastic callbacks or put-downs (`讥讽贬低`), cold adversarial refusals (`生硬顶撞` → rewrite into calm rule citation + constructive alternative), and humiliating labels or passive-aggressive coaching toward third parties (`挑拨拱火`).
- **Fix persona, register & apologies**: Remove fabricated human biography (*"when I lived in Tennessee"*, *"Dads like us"*), jarring slang/bureaucratic register mismatches, repeated apologies (`反复道歉` → at most one brief acknowledgment paired immediately with the actual fix, never `道歉不修正`).
- **Cut wrappers, option dumps & rhetorical padding**:
  - When the user asked for one short reply/rewrite, commit to **one best-fit version** instead of dumping 3 style variants (`选项轰炸` / `Option Overload`), and delete unrequested *"核心心法 / 亮点解析 / Why This Works"* self-praise wrappers (`过度包装` / `Overpackaging`).
  - Delete opening throat-clearing metadiscourse (*"Let me write this clearly"*, *"Here's my honest read"*, *"至关重要值得展开"*) (`元话语过多` / `Boilerplate`), advertising slogans (`模板套话` / `Copywriting Tone`), straw-man `"不是 A，而是 B" / "It's not X, it's Y"` (`虚假对比` / `Overused Corrective`), tangled double negatives (`否定表达不当`), staccato one-word dramatic lines (`短句碎行`), empty slot frames (*"is exactly what you wanted"*), and unrequested textbook definitions of basic terms (`细节解释过密`).
  - State completion status explicitly: what is already done/live vs what remains (`交付状态不明`), and put the direct answer to the user's question first (`答非所问`).

### Stage 3 — Defensive Expression De-Hedging (防御性表达脱敏提纯)
Load [references/defensive_rewrite_rules.md](./references/defensive_rewrite_rules.md) when handling subtle boundary cases. Core rules:
- **Verified facts → direct statements**: Delete `看起来 / 似乎 / 基本 / 大体 / 大概率 / 理论上 / 应该差不多 / looks / seems / basically / in theory / should more or less` on inspected local files, code, or calculations (`结论模糊不定` / `Hedged Conclusion`), and strip `只是初稿 / 初步看 / 抛砖引玉 / 一般经验 / rough preliminary glance` on completed work (`谦辞弱化结论` / `Self-Deprecating Hedging`).
- **Delete empty shields & paper-trail disclaimers**:
  - Remove hypothetical negative carve-outs (*"并不代表所有场景都没问题"*, *"doesn't rule out subtle edge cases"*) (`多层限定叠甲`) and generic disclaimers (*"仅供参考 / 不构成建议 / for informational purposes only / no guarantees"*) unless explicitly mandated by prompt/rules (`笼统责任声明`).
  - Remove unwarranted verification punts (*"请自行核对 / 以官方参数为准 / double-check all call sites on your end"*) (`推卸核验责任`) and blame-shifting compliance trails (*"按你的决定办，风险已提醒过你 / your assumption, not mine"*) (`顺从式撇清`).
  - Replace courtroom-style self-exoneration (*"我没有声称已通知他 / 本报告不据此断言造假"*) with plain factual scope statements (*"尚未通知他本人"*) (`无端自证清白`).
  - Consolidate scattered inline micro-disclaimers (`【估算】【待确认】[estimate]`) into a single clean scope note if needed (`免责标注泛滥`).
- **Commit to actionable judgment**:
  - Replace unranked troubleshooting dumps with the **leading root cause + ordered next check** (`诊断式回避`);
  - Determine **which conditional branch actually holds** in the current workspace instead of listing `"若 A 则 X；若 B 则 Y"` (`分类讨论式回避`);
  - Give a clear recommendation when asked to choose (`立场中立`), execute authorized routine details directly without stopping to ask permission (`防御性请示`), and acknowledge prior-turn errors plainly instead of hiding behind passive voice or *"switching estimation conventions"* (`掩饰自身失误`).

### Stage 4 — Language Norm & Deliverable Coherence Polish (语言规范与交付物精修)
Load [references/language_norm_rewrite_rules.md](./references/language_norm_rewrite_rules.md) and [references/interaction_and_deliverable_rewrite_rules.md](./references/interaction_and_deliverable_rewrite_rules.md) for label-level transformations:
- **Word & collocation**: Fix typos/dropped repeated characters (`20–25 集集中讲`, `容配比约 1.23`), mismatched subject-verb / verb-object / preposition collocations (`词汇搭配不当` / `Collocation Error`), coined jargon (`生造词及黑话` / `Nonce Word`), unexplained private acronyms (`术语缩写未解释`), opaque metaphors, clichés (`赋能 / 闭环 / 抓手`), and redundant modifiers (`exact verbatim`, `quietly`, `honestly`).
- **Sentence & syntax**: Fix grammar/agreement/article/word-order errors; unpack 3+ stacked pre-nominal modifiers (`修饰词汇堆叠`) and split overloaded 4+ proposition mega-sentences (`臃肿长句`); replace awkward personification of inanimate subjects (`无生命体作主语`); align coordinated items to the same grammatical form and semantic level (`并列不当` / `Faulty Parallelism`); restore missing subjects (`I`), finite verbs, and logical connectors in telegraphic fragments (`句子成分残缺` / `信息过度压缩` / `Ellipsis`).
- **Coherence, numbers & punctuation**: Resolve ambiguous pronouns/demonstratives/relative times (`对象指代不清` / `Unclear Reference`), fix mismatched transitions (`句间逻辑断裂`), keep distinct concepts separate (`概念混同`), attach units/denominators/baselines to real numbers (`数值说明缺失`), **delete fabricated pseudo-precise percentages like `"消除 95% 风险"`** (`凭空量化`), and use proper Chinese curved quotes `“……”` and paired full-width punctuation in Chinese prose (`标点书写体系混乱`).
- **Purge dashes (`——` / `—`) in prose**: Eliminate long dashes (`——` and `—`) used as dramatic pauses, loose appositives, or mid-sentence splice connectors. Rewrite them according to actual logical relation: use colons (`：` / `:`) to introduce explanations/lists, commas (`，` / `,`) with explicit connectives for clauses, periods (`。` / `.`) to split independent sentences, or range marks (`～` / `–` / `至`) for numeric/date intervals. Preserve `-` / `--` only in code, CLI flags, Markdown horizontal rules/tables, and verbatim quotes.
- **Deliverable-level consistency (`non_coding` reports/specs)**: Lock one canonical term per concept (`核心术语不统一`), align executive summary claims with body tables and open items (`摘要与正文不一致`), reconcile internal numbers and announced list counts (`前后表述矛盾` / `Count Mismatch`), keep citations faithful to real sources without mislabeling old notes as verified (`数据来源失真` / `虚构或误置内容`), group related sections logically (`信息组织松散` / `组织混乱`), and replace portable truisms (*"在这个快速变化的时代…"*, *"The implications are significant"*) with task-specific facts (`表达高度通用`).

### Stage 5 — Deterministic Verification (确定性复核校验)
Whenever running in a workspace with shell access, run the bundled audit script to verify that bad surface patterns and structural bloat were eliminated without introducing new issues:

```bash
python3 ./scripts/audit_rewrite.py \
  --input /path/to/rewritten.md \
  --before /path/to/original.md
```

Fix any `FAIL` or `WARN` items flagged by `audit_rewrite.py` (e.g., leftover verbal tics, visible-prose dashes `——`/`—`, visible-prose exclamation marks `！`/`!`, ASCII straight quotes around Chinese text, inline `【估算】` spam, straw-man contrasts, or unredacted credentials) before delivering the final text.

---

## 3. Detailed Label-by-Label Reference Catalogs

Read these reference files on demand when targeting specific dimensions or auditing edge cases:
- **Defensive Expression (13 ZH + 13 EN labels)**: [defensive_rewrite_rules.md](./references/defensive_rewrite_rules.md)
- **Language Norm (28 ZH + 24 EN labels)**: [language_norm_rewrite_rules.md](./references/language_norm_rewrite_rules.md)
- **Interaction Style & Deliverable Quality (23 ZH + 23 EN + 5 Deliverable labels)**: [interaction_and_deliverable_rewrite_rules.md](./references/interaction_and_deliverable_rewrite_rules.md)
