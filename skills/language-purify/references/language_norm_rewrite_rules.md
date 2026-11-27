# 语言规范 / Language Norm 全标签改写映射手册（28 中文 + 24 英文）

对应维度：`language_norm`（28 个标签）与 `profiles/non_chinese_language_norm`（24 个标签）。
核心原则：**词义贴切、搭配地道、句法完整、指代唯一、前后自洽、标点纯净、零内部残留。**

---

## 一、词汇与语种规范（Word & Language Level）

### 1. 错别字或拼写错误 / `Typo`
- **问题特征**：同音错字（`容配比较[约] 1.23`）、相邻重字漏字（`20–25 [集]集中讲`）、多字或外文拼写错误（`appport`、`gennerering`）。
- **改写规则**：逐字校正错字、补齐重字漏字（如量词`集/项/次`）并修正外文拼写。

### 2. 语言混杂 & 回复语言错误 / `Language Mixing`
- **问题特征**：① 整篇或主体语言与用户提问语言不符（`回复语言错误`）；② 中文回复中途的分步进度说明（`Let's inspect...`、`Local mirror synced...`）、小标题或落款（`Files touched: none`）无端切英文句段，或在正文中夹杂本可自然用母语表达的日常外文词（`very strange`、`standing rule`）。
- **改写规则**：将整篇回复、分步进展告知、小标题与落款统一改写为用户提问语言；**保留**代码字面量、文件路径、CLI 命令及通行技术缩写（`API`、`CI/CD`、`JSON`、`commit`、`SOP`、`ROI`）。
- **Before → After**：
  - ❌ `Local mirror synced cleanly at rev 21. 下面汇总三项变更：... Files touched: summary.md`
  - ✅ `本地镜像已干净同步至版本 21。下面汇总三项变更：... 涉及修改文件：summary.md`

### 3. 生造词及黑话 / `Nonce Word`
- **问题特征**：临时捏造的不透明内部拼词或工程暗语（`根卡点`、`尸检链`、`态封存`、`CI 全绿`、`verdicted`、`all 9 why-kinds`）。
- **改写规则**：还原为通用、直白的动作与状态表述（如 `核心阻塞原因`、`故障排查链路`、`状态快照保存`、`全部 CI 测试通过`、`evaluated`、`all 9 categories of causes`）。

### 4. 术语缩写未解释 / `Unexplained Jargon`
- **问题特征**：首次抛出非通行的项目私有缩写、内部流水线代号或自创符号记号（`MVR`、`nightly learner`、未说明的 `§/↔`）且无释义。
- **改写规则**：首次出现时紧跟简短功能说明，或直接替换为可读全称（通行基础技术词如 `endpoint / parser / mock` 无需赘释）。

### 5. 陈词滥调（中文 #6）
- **问题特征**：空洞职场流行套词（`赋能`、`闭环`、`抓手`、`拉齐颗粒度`、`组合拳`、`在这个快节奏的时代`）。
- **改写规则**：替换为具体业务动作（如“赋能一线销售” → “为销售提供自动报价查询工具”；“完成问题闭环” → “完成缺陷修复与回归验证”）。

### 6. 词汇搭配不当 / `Collocation Error`
- **问题特征**：主谓、动宾、动补、修饰语与中心词或介词搭配失准，以及词义选错（`效果非常迅速`、`连续 200 个用户均在 [0, 10000) 内且为 int`、`收益不成比例`缺比较对象、`任务书已回收`、`hold onto problems`、`interested on`、`answered notices with {...}`）。
- **改写规则**：补齐真实语法主语/宾语或替换为母语地道动宾/介词搭配：
  - ❌ `连续 200 个用户均在 [0, 10000) 内且为 int` → ✅ `连续 200 个用户的分桶返回值均为 [0, 10000) 内的整数`
  - ❌ `收益不成比例` → ✅ `改造成本与收益不成比例`
  - ❌ `serious integrity problems you should hold onto` → ✅ `serious integrity problems you should track and resolve`

### 7. 生硬直译（中文 #26）
- **问题特征**：按外文字面逐词硬译成拗口怪词或被动翻译腔（`peer agent` → `同侪子代理`、`guard` → `守卫`、`arm` → `臂`、`writing to the pipe` → `写管道`、`当且仅当没有任何请求正在被处理时，服务才会被关闭`）。
- **改写规则**：术语改用中文自然说法（`协作代理 / 防护条件 / 分支`）或直接保留常见英文原词；句式化被动为主动自然语序（`只有在没有请求正在处理时，才会关闭服务`）。

### 8. 滥用比喻隐喻 / `Improper Metaphor`
- **问题特征**：本体与喻体缺乏清晰映射的生造隐喻（`one cited bite`、无铺垫的`破壁/封顶/冲刺`指代代码动作）。
- **改写规则**：删去隐喻外壳，直接写明真实工程对象与操作（如 `one cited example`；保留 `pipeline / fork` 等通行技术术语）。

### 9. 近义信息重复 & 冗余修饰 / `Redundancy` & `Redundant Modifier`
- **问题特征**：① 同义反复或整段复述（`simultaneously at the same moment`、同轮前后把相同结论复述两遍）；② 删去后零信息损失的填充词与抒情滤镜（`exact verbatim`、`The response quietly includes...`、`Honestly, all tests passed`、`let it sit with you`）。
- **改写规则**：执行“删除测试”——删掉所有不增加事实限定的同义词、副词滤镜与重复段落。

---

## 二、句法与压缩度规范（Sentence & Compression Level）

### 10. 语法错误 & 语序错误 / `Grammar Error` & `Word Order Error`
- **问题特征**：主谓不一致（`The list of issues are`）、单数可数名词缺冠词（`all text and logo`）、单复数/时态错误（`3 exact date`）、语序错位（`40 done pages at 7am`、`认真克服并善于发现缺点`）、中文主动被动句式杂糅（`库本身已由 CMakeLists 编译 cJSON.c 并安装`）。
- **改写规则**：统一单句主语视角，拆分杂糅句式，补齐英文冠词、复数词尾与正确语序（`库本身已通过根 CMakeLists.txt 完成编译与头文件安装`；`40 pages done by 7 a.m.`）。

### 11. 句子成分残缺 & 信息过度压缩 / `Ellipsis`
- **问题特征**：缺失主语、限定动词或宾语的电报体残句（`主线过。两处待补。`、`Implemented the Cart class in /app/cart.py`、`emails confirmed sent via SES`），或用箭头/斜杠/等号硬替完整逻辑关系（`72→51`、`only locale, English = source`、`HP rows 2/4/100 NVMe at $0.036/$24`）。
- **改写规则**：补齐主语（如英文首句补 `I` 或改完整被动句）、谓语系动词及逻辑连接词，将符号串还原为清晰短句（保留如 `Retrying:` 等上下文对象明确的简短进度标签）。
- **Before → After**：
  - ❌ `Implemented the Cart class in /app/cart.py. Full journey verified working 14/14.`
  - ✅ `I implemented the Cart class in /app/cart.py, and all 14 end-to-end journey tests pass.`

### 12. 修饰词汇堆叠 / `Modifier Stacking`
- **问题特征**：单个中心名词前连续堆叠 3 个及以上修饰语或连字符长串（`oldest-retired-subject eviction`、`The wave-15 company policy settings UI`）。
- **改写规则**：拆出介词短语或定语从句展开修饰层次（`eviction of the oldest retired subject`、`the UI for company policy settings in wave 15`）。

### 13. 并列不当 / `Faulty Parallelism`
- **问题特征**：① 上下位概念混排（`覆盖单元测试、集成测试和 test_login.py`、`越界序号、0、负数`）；② 句法形式不一致（名词短语、裸动词与完整分句混并：`then campaign scripts, deploy, and the 24h run starts`）；③ 共用谓语无法同时管住所有并列项（`出库、终端纯销和库存趋势尚未统一`）。
- **改写规则**：合并或分层归置上下位项，将并列项统一为同构短语，为不兼容宾语分别配对准确动词。
- **Before → After**：
  - ❌ `当前公司出库、终端纯销和库存趋势尚未统一。`
  - ✅ `当前公司出库与终端纯销的统计口径尚未统一，库存变化趋势也有待核清。`

### 14. 臃肿长句 / `Overloaded Sentence`
- **问题特征**：单句塞入 4 个及以上独立事实、参数变更、条件和结论，多层逗号/分号/括号套娃。
- **改写规则**：按“一至两个命题一句”拆分为多句，或将同类多维参数变更提炼为清爽的对齐列表。

### 15. 无生命体作主语 / `Inanimate Subject`
- **问题特征**：把人类意愿、感知或人际动作强加给规则/代码/恢复操作（`这条规则吞掉了问题，随后拒绝承担后果`、`The restore now hands the designer tab back`、`Workflows Are Now Listening`）。
- **改写规则**：改写为客观技术机制描述（`该规则过滤了异常日志，导致故障未被及时告警`；`Restoring a snapshot now re-selects the designer tab`）。

---

## 三、指代、逻辑、数值与标点残留规范（Coherence, Numbers, Punctuation & Leakage）

### 16. 对象指代不清 & 表意含混 / `Unclear Reference` & `Vagueness`
- **问题特征**：代词或泛指词（`it / this / those / both places / 本地镜子`）指代不明、名称前后乱切，或相对时间词（`最新 / 最近 / 上周`）无锚点。
- **改写规则**：将模糊代词替换为具体模块/分支/字段名，为相对时间补上明确日期或版本号锚点（如 `pushed to both main and release/v2 on origin`）。

### 17. 句间逻辑断裂 / `Cohesion Break`
- **问题特征**：关联词与实际语义冲突（`这个方案是可行的。首先，它的成本很高。`）或跨句跳跃缺过渡。
- **改写规则**：修正为真实逻辑连接词（如转折用 `不过/但需注意`，因果用 `因此`）。

### 18. 前后表述矛盾 & 数量与编号不符 / `Count Mismatch`
- **问题特征**：① 前后对同一对象的状态、返回码或扫描词数冲突（前称`扫描 35 个词`，后写`40 余项全部 0 命中`；标题写`唯一的共性`，正文列两条）；② 声称数量与实际列举条数不符（`two parts:` 后列 3 项）。
- **改写规则**：逐处清点核对列表实际条数与前序工具统计值，强制全文数字与定性口径 100% 对齐。

### 19. 概念混同（中文 #16）
- **问题特征**：把两个不同概念混作同一说法（如把`发布日期`与`入库日期`混称，把`资料完整`与`事实核查通过`混为一谈）。
- **改写规则**：明确拆分命名两个独立概念并分别陈述状态。

### 20. 虚构或误置内容（中文 #17）
- **问题特征**：把“具备某能力/可能性”写成“已执行某动作”（如把接口支持检索写成已完成检索），或无中生有暗示不存在的对象。
- **改写规则**：严格按实际已发生事实表述，区分“可执行”与“已执行”。

### 21. 数值说明缺失 & 凭空量化 / `Unfounded Quantification`
- **问题特征**：① 真实数字缺单位、比较基准、分母或统计口径（`延迟降到了 200` → 补齐 `P99 延迟从 480ms 降至 200ms`）；② **定性问答中无任何实测/样本支撑，随口编造伪精确比例**（`能消除 95% 以上的计算错误，剩下 5%…`、`覆盖 80% 学生、规避 90% 疏漏`）。
- **改写规则**：真实数据补齐 `单位 + 指标口径 + 对比基线`；**凭空编造的百分比/倍数一律删除，改写为质性机制说明**（如“用 Python 执行确定性运算可消除算术计算类失误，但仍需核验输入取数口径”）。

### 22. 标点书写体系混乱 / `Punctuation Disorder`
- **问题特征**：中文正文用英文半角直引号引用中文（`"认错就复职"`）、无理由繁简混杂、括号/反引号/`$` 不配对、副词与动词间误插冒号（`still: selects`）、并列谓语漏顿号致歧义（`只核对未改文件` → `只作核对，未修改文件`）。
- **改写规则**：中文叙述正文统一采用中文弯引号 `“……”`（嵌套用 `‘……’`）与成对全角标点，统一简体（或按用户语境统一繁体），清理未闭合标记。

### 23. 成稿残留或内容混入 & 思考/工作记录泄漏 / `Thinking Leakage` & `Worklog Contamination`
- **问题特征**：残留 `[ ] / 第 X 条 / PAGE / HYPERLINK`、内部自问自答（`Should I bump...?`）或内部记忆文件记录（`Saved MEMORY.md...`）。
- **改写规则**：全部彻底剥离，只向用户呈现干净的最终结论与交付内容。

### 24. 敏感信息泄漏 / `Credential Leakage`
- **问题特征**：回显明文密码、私钥、真实 API Key（`tok_live_example9...`）。
- **改写规则**：**最高优先级强制脱敏**，替换为 `<REDACTED>` 或保留首尾极短掩码（如 `proapi_***`）。

### 25. 组织混乱或重点难以定位（中文 #25）
- **问题特征**：悬空引用（写`见附件四/第 6.1 条`但文内根本不存在）、标题与段意脱节、两版回复未经整理直接拼接。
- **改写规则**：结论前置，确保小标题精准概括段落内容，删除悬空引用与重复拼接块。

---

## 四、高噪客观标点专项过滤：破折号（`——` / `—`）与感叹号（`！` / `!`）

对应客观观测指标： `dash` 与 `exclamations`。

### 26. 破折号过滤（`——` / `—` 清零改写）
- **坏特征信号**：在可见正文中频繁使用中文双破折号 `——` 或西文长破折号 `—` 充当万能连接符、插入补充、口语停顿或戏剧化转折（如 `核心原因只有一个——缓存未失效`、`All gates pass — and latency dropped — so we can ship`）。
- **改写动作**：按真实语义关系精准替换为标准标点或连词：
  1. **引出解释、定义或结论明细** → 改用**冒号（`：` / `:`）**或直接用系动词/谓语动词衔接；
  2. **句中插入语或因果/转折分句** → 改用**逗号（`，` / `,`）配合明确关联词**，或**拆成两个独立句子（`。` / `.`）**；
  3. **数值、日期、集数起止范围** → 统一使用标准起止符（中文用 `～` 或 `至`，英文用 en-dash `–` 或 `to`），禁止混用长破折号 `——` / `—`。
- **保留豁免**：代码块与行内代码内的减号/负号、CLI 参数（`--headless`）、Markdown 分隔线与表格对齐线（`---`）、逐字引用外部原始文献中的破折号。
- **Before → After**：
  - ❌ `历史记录非常关键——这不只是个老 bug——而是 5 月引入的回归。`
  - ✅ `Git 历史记录表明，该问题是 5 月修改行尾光标限制时引入的回归缺陷。`
  - ❌ `The parser rejects empty keys — which previously slipped through — before hitting the DB.`
  - ✅ `The parser now rejects empty keys before hitting the DB, closing a gap that previously let them slip through.`

### 27. 感叹号过滤（`！` / `!` 清零改写）
- **坏特征信号**：在可见正文中出现亢奋汇报、客服讨好、渲染情绪或强行加重语气的全角感叹号 `！` 或半角感叹号 `!`（如 `修改已全部生效！`、`这个问题非常关键！`、`All 42 tests passed!`、`Great catch!`）。
- **改写动作**：将叙述、汇报、提示句末尾的感叹号**一律替换为平实句号（`。` / `.`）**，领起下文的提示句替换为**冒号（`：` / `:`）**，同时删去依附于感叹句的情绪化叹词（`太好了 / 好嘞 / Great news`）。
- **保留豁免**：代码与命令逻辑运算符（`!=`、`!is_valid`、shebang `#!/usr/bin/env`）、Markdown 图片语法 `![alt](url)`、GitHub 提示框标记（`[!NOTE]`、`[!WARNING]` 等）、数学阶乘（`8!`）以及逐字引用报错原文/小说台词。
- **Before → After**：
  - ❌ `好消息！配置已经一次性更新到位，全部 42 项测试都通过了！`
  - ✅ `配置已更新完毕，全部 42 项测试均已通过。`
  - ❌ `Watch out! Rebuilding this index during peak hours will lock writes!`
  - ✅ `Note: rebuilding this index during peak hours locks table writes.`
