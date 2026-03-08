# Comment Moderator Copilot — 产品需求文档 (PRD) v1

> **版本**: v1.0 | **更新日期**: 2026-02-19  
> **状态**: 待评审 | **负责人**: 产品团队

---

## 一、文档目的与范围

本文档为 Comment Moderator Copilot 的**一体化产品需求文档**，整合：

- 仪表盘设计、交互流程与原型规范
- 置信度逻辑、批量处理、黑名单管理
- 功能性需求清单
- 3–6 个月功能路线图与成功指标
- 面向投资人/内部高管的陈述要点

用于指导开发、设计与融资沟通。

---

## 二、置信度区间与处理规则（核心逻辑）

### 2.1 置信度定义

**置信度 (Confidence Score)**：AI 对评论分类结果的确定性程度，范围 0–100。

- **高置信度**：模型对分类结果非常确定
- **低置信度**：模型存在歧义或边界模糊，建议人工介入

### 2.2 置信度区间与自动处理/人工复核映射规则（明确）

| 置信度区间 | 处理路径 | 系统行为 | UI 展示 |
|-----------|---------|---------|---------|
| **≥ 80** | 自动处理 (Auto-Process) | **直接执行**推荐动作（自动回复/隐藏/举报），无需人工确认 | 绿色徽章，「已自动处理」 |
| **< 80** | 人工复核队列 (Human Review) | 必须人工决策，AI 仅提供建议与备选分类 | 橙色徽章，「需人工」 |

**实现说明**：

- 后端/API：`if confidence_score >= 80 then processing_tier = "auto" else processing_tier = "human_review"`
- 前端：根据 `processing_tier` 或 `status` 字段渲染对应徽章与文案
- 不展示任何「AI Review Queue」「Approved」「Edited & Sent」「Pending」等中间态

### 2.3 高置信度自动回复/处理

- **阈值**：置信度 ≥ 80 时，系统自动执行推荐动作
- **动作类型**：根据分类自动选择
  - Positive/Neutral → 自动回复
  - Hostile → 自动隐藏
  - Spam → 自动举报
- **无中间队列**：高置信度评论不进入任何「待复核」队列，直接完成处理

### 2.4 简化队列设计（仅保留两类）

- **移除**：AI Review Queue、Approved/Edited & Sent/Pending 等中间态
- **保留**：仅两个状态
  1. **Auto-Processed** — 已自动处理（含自动回复）
  2. **Human Review Queue** — 需人工逐条决策

### 2.5 置信度在 UI 中的显式展示

- 每条评论显示 **置信度数值**（0–100）及 **颜色编码**：
  - 绿色：90+（高）
  - 黄色：70–89（中高）
  - 橙色：50–69（中低）
  - 红色：<50（低）
- 处理路径文案需与 2.2 节一致，避免模糊表述（如「待处理」「排队中」等）

---

## 三、批量处理功能（Batch Processing）

### 3.1 用户故事

> 作为创作者，我希望能够对需人工复核的评论进行批量操作，以减少逐条审核的时间，提升审核效率。

### 3.2 功能设计

#### 3.2.1 操作流程

```
筛选 → 勾选（全选/部分选）→ 选择动作 → 确认执行
```

1. **筛选**：按 Category、Confidence、Status、Date、User Tag 等条件筛选
2. **勾选**：支持「全选当前页」「全选符合筛选条件」「手动勾选」
3. **批量动作**：
   - 批量通过 (Approve All)
   - 批量拒绝 (Decline All)
   - 批量加入黑名单 (Add to Blacklist)

#### 3.2.2 一键批量处理（Process All）

- **位置**：Overview 页顶部，与 KPI 卡片同级
- **文案**：「Process All Pending」或「一键处理全部」
- **行为**：对当前 Human Review Queue 中所有待处理评论执行「批量通过」
- **样式**：主 CTA，蓝色/靛蓝，闪电或播放图标
- **交互**：点击前可弹出确认框，显示将处理的条数

#### 3.2.3 UI 交互（Comments 页批量操作栏）

- 表格每行有 **复选框**
- 表头有 **全选** 复选框
- 勾选后顶部出现 **批量操作栏**：
  - 显示已选数量：「已选 12 条」
  - 按钮：`批量通过` | `批量拒绝` | `加入黑名单` | `取消选择`
- 执行前弹出确认对话框，列出将执行的动作

#### 3.2.4 约束与安全

- 批量操作仅对 **Human Review Queue** 中的评论生效
- 批量加入黑名单时，需二次确认并显示将加入的用户列表
- 支持撤销（Undo）最近一次批量操作（可选，MVP 后可迭代）

### 3.3 原型示意（批量操作栏）

```
┌─────────────────────────────────────────────────────────────────┐
│ Comments 页面 — 批量操作栏                                        │
│                                                                  │
│ [✓] 已选 12 条  [批量通过] [批量拒绝] [加入黑名单] [取消选择]       │
│                                                                  │
│ ☐ | Comment              | Category | Confidence | Status | ...  │
│ ☑ | "Interesting take..." | PA       | 65         | 需人工   | ... │
│ ☑ | "Could be shorter"   | PA       | 72         | 需人工   | ... │
│ ...                                                              │
└─────────────────────────────────────────────────────────────────┘
```

### 3.4 原型示意（Overview 一键处理按钮）

```
┌─────────────────────────────────────────────────────────────────┐
│ Overview 页 — KPI 卡片行下方                                      │
│                                                                  │
│  [今日新评论 147] [AI 处理率 82%] [需要处理 26] [用户满意度 87%]   │
│                                                                  │
│  [⚡ Process All Pending]  ← 主 CTA，蓝色，闪电图标               │
│                                                                  │
│  ┌─ Processing Funnel ─────────────────────────────────────┐   │
│  │ Total Comments (147)                                     │   │
│  │   ├─ Auto-Processed (89, 61%)                             │   │
│  │   └─ Human Review Queue (58, 39%)                         │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 四、黑名单管理（Blacklist Management）

### 4.1 黑名单风险评分 (Risk Score)

| 维度 | 权重 | 说明 |
|------|------|------|
| 负面评论比例 | 0–40 | (Hostile + PA) / 总评论数 |
| 攻击性评论频率 | 0–30 | Hostile 评论数量阈值 |
| 被隐藏/举报比例 | 0–20 | 创作者隐藏或举报的比例 |
| 短期激增 | 0–10 | 24h 内评论数异常增多 |

**风险分数**：0–100，≥80 时 AI 建议加入黑名单。

### 4.2 AI 建议 vs 人工覆盖

- **AI 建议**：当 risk_score ≥ 80 时，在「待加入黑名单」列表中展示，**不自动执行**
- **人工覆盖**：创作者可手动加入/移除黑名单，不受 AI 建议限制
- **建议列表**：单独 Tab「建议加入黑名单」，展示 AI 推荐用户及理由，创作者可批量通过/拒绝

### 4.3 导入/导出

| 功能 | 格式 | 说明 |
|------|------|------|
| **导出** | CSV / JSON | 字段：username, added_at, reason, risk_score |
| **导入** | CSV | 必填：username；可选：reason |
| **导入校验** | - | 重复用户提示、格式错误提示 |

### 4.4 黑名单触发规则（可配置）

| 规则 | 默认 | 可配置 |
|------|------|--------|
| Risk score ≥ 80 | 建议加入（不自动） | 可设为自动加入 |
| 24h 内 3+ Hostile | 建议加入 | 可配置阈值 |
| Spam 被举报 5+ 次 | 建议加入 | 可配置 |

---

## 五、仪表盘与交互流程

### 5.1 四大模块结构

| 模块 | 核心功能 | 主要用户 |
|------|---------|---------|
| **Overview** | KPI、处理漏斗、实时评论流、一键处理 | 创作者日常查看 |
| **Comments** | 筛选、表格、批量操作、分类分布 | 评论审核与批量处理 |
| **Users** | 用户画像、黑名单、建议加入黑名单 | 社区管理 |
| **AI Performance** | 准确率、置信度校准、错误模式 | 产品/算法优化 |

### 5.2 仪表盘布局（ASCII 示意）

```
┌─────────────────────────────────────────────────────────────────┐
│                    Comment Moderator Dashboard                   │
├─────────────┬──────────────┬──────────────┬────────────────────┤
│  Overview   │  Comments    │   Users      │   AI Performance   │
│  (总览)     │  (评论分析)   │  (用户分析)   │   (AI 性能)        │
└─────────────┴──────────────┴──────────────┴────────────────────┘
```

### 5.3 Hero 流程（主流程）

```
新评论到达 → AI 分类（含置信度）→ 按置信度分流
                                    ├─ ≥80 → 自动处理（含自动回复）→ 完成
                                    └─ <80 → 人工复核队列 → 创作者逐条/批量决策 → 完成
```

### 5.4 Secondary 流程（次要流程）

1. **批量处理**：对需人工复核的评论，筛选 → 勾选 → 批量通过/拒绝/黑名单
2. **黑名单管理**：查看建议 → 确认加入/拒绝 → 导出/导入
3. **反馈闭环**：用户纠正分类 → 记录 → 用于 Prompt/RAG 优化

### 5.5 仪表盘各模块交互流程

#### Overview 页

```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ 今日新评论    │ │ AI 处理率     │ │ 需要处理      │ │ 用户满意度    │
│    147       │ │   82%        │ │    26         │ │   87%        │
│  ↑12% vs 昨天│ │  ↑5% vs 上周 │ │  ↓8% vs 昨天 │ │  →0% vs 上周 │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘

[⚡ Process All Pending]

总评论 (147)
  ├── 🟢 Auto-Processed (89, 61%) — 置信度≥80 自动处理（含自动回复）
  │     ├── Auto-Replied: 72
  │     ├── Auto-Hidden: 12  
  │     └── Auto-Reported: 5
  └── 🟠 Human Review Queue (58, 39%) — 置信度<80 需人工
        ├── Processed: 32
        └── Pending: 26

实时评论流:
  🟢 14:32 "Great video!" → Positive (97) → Auto-replied
  🟠 14:31 "Could be shorter" → PA (72) → 需人工
  🟢 14:30 "What mic?" → Neutral (95) → Auto-replied
  🔴 14:28 "This sucks" → Hostile (91) → Auto-hidden
```

#### Comments 页

```
Filters: Category | Confidence | Status | Date | User Tag | Search
[Apply] [Reset]

[✓] 已选 N 条  [批量通过] [批量拒绝] [加入黑名单] [取消选择]  ← 勾选后显示

| ☐ | Comment | Category | Confidence | Action | User Tag | Status | Actions |
| ☑ | ...     | PA       | 72         | Reply | unknown  | 需人工  | View... |
```

#### Users 页

```
用户行为分布: Loyal Fans 45% | Critics 28% | Casual 22% | Trolls 3% | Spammers 2%

Top Commenters:
# | Username | Comment Count | Distribution | Tag | Actions

黑名单管理:
| Username | Added | Reason | Actions |
[导出黑名单] [导入] [添加手动]
```

#### AI Performance 页

```
AI 分类准确度: 84.2% (↑4.2% vs 上月)
By Category: Positive 92% | Neutral 88% | Hostile 95% | Spam 97% | PA 72%

Confidence Calibration:
  90-100: 96.5% accuracy | 70-89: 83.2% | 50-69: 64.8% | 0-49: 42.1%

Top Error Patterns: PA→Neutral | Positive→Neutral | Neutral→PA | Non-English
```

### 5.6 仪表盘截图占位

> **操作**：将实际仪表盘截图保存至 `docs/screenshots/` 并在此处引用，建议包含：
> - Overview：KPI 卡片、处理漏斗、实时评论流、一键处理按钮
> - Comments：筛选栏、表格、批量操作栏
> - Users：黑名单管理、建议加入列表
> - AI Performance：准确率、置信度校准图

---

## 六、功能性需求清单

### 6.1 必须实现 (P0)

| ID | 需求 | 说明 |
|----|------|------|
| F-001 | 置信度区间与处理路径映射 | 按 2.2 节规则实现，≥80 自动 / <80 人工，UI 显式展示 |
| F-002 | 批量勾选与批量操作 | 支持全选、批量通过/拒绝/黑名单，Comments 页批量操作栏 |
| F-003 | 一键批量处理 (Process All) | Overview 页对 Human Review 队列一键批量通过 |
| F-004 | 黑名单建议列表 | 单独展示 AI 建议，人工确认后加入 |
| F-005 | 黑名单导入/导出 | CSV/JSON 格式，明确字段定义 |

### 6.2 应该实现 (P1)

| ID | 需求 | 说明 |
|----|------|------|
| F-006 | 黑名单风险评分可配置 | 阈值可调 |
| F-007 | 批量操作撤销 | 支持撤销最近一次批量操作 |
| F-008 | 反馈闭环记录 | 用户纠正写入 feedback_log |

### 6.3 可以实现 (P2)

| ID | 需求 | 说明 |
|----|------|------|
| F-009 | 筛选预设保存 | 保存常用筛选条件 |
| F-010 | 批量操作审计日志 | 记录谁在何时执行了哪些批量操作 |

---

## 七、3–6 个月功能路线图

### 第 1–2 月：MVP 与核心闭环

| 里程碑 | 内容 |
|--------|------|
| M1 | 置信度逻辑上线，两队列（自动处理 / 人工复核） |
| M2 | 批量处理（筛选 + 勾选 + 批量通过/拒绝）+ 一键 Process All |
| M3 | 黑名单建议列表 + 导入/导出 |
| M4 | 基础反馈闭环（纠正记录 → feedback_log） |

### 第 3–4 月：体验与效率

| 里程碑 | 内容 |
|--------|------|
| M5 | 批量操作撤销、筛选预设 |
| M6 | 多语言评论支持（西班牙语、葡萄牙语等） |
| M7 | 回复建议接受率追踪、User-Friendly Score 看板 |
| M8 | RAG 知识库接入，相似案例检索 |

### 第 5–6 月：智能化与规模化

| 里程碑 | 内容 |
|--------|------|
| M9 | 自动 Prompt 优化建议（基于错误模式） |
| M10 | 多频道/多创作者管理 |
| M11 | API 开放，支持第三方集成 |
| M12 | 高级黑名单规则引擎（自定义规则） |

---

## 八、成功指标

### 8.1 技术指标

| 指标 | 定义 | 目标 |
|------|------|------|
| **分类准确率** | 正确分类 / 总分类数 | ≥ 85% |
| **False Positive Rate** | 误判为负面 / 总正面 | < 5% |
| **False Negative Rate** | 漏判 Hostile / 总 Hostile | < 3% |
| **处理延迟** | 评论到达 → 处理完成 | P95 < 30s（自动），< 5min（人工） |
| **置信度校准误差** | 预测置信度 vs 实际准确率 MAE | < 10% |

### 8.2 业务指标

| 指标 | 定义 | 目标 |
|------|------|------|
| **人工审核时间减少** | 使用 AI 后 vs 纯手动，每日节省时间 | ≥ 50% |
| **用户满意度** | 创作者确认 AI 分类正确的比例 | ≥ 85% |
| **批量处理使用率** | 使用批量操作的创作者占比 | ≥ 60% |
| **留存率** | 30 天留存 | ≥ 70% |
| **User-Friendly Score** | 综合接受率、撤销率等 | ≥ 85% |

### 8.3 商业化信号（可选追踪）

- 付费转化率（如有订阅模式）
- 单创作者处理评论量（规模指标）
- NPS（Net Promoter Score）

---

## 九、面向投资人/内部高管的陈述要点

### 9.1 痛点 (The Problem)

| 痛点 | 具体表现 |
|------|---------|
| **评论量爆炸** | 头部创作者每日收到数百至数千条评论，无法逐条回复 |
| **负面评论处理难** | 被动攻击型、隐晦攻击型评论难以识别，易引发社区冲突 |
| **时间成本高** | 纯手动审核耗时巨大，挤占内容创作与运营时间 |
| **回复质量不稳定** | 情绪化回复易引发二次冲突，缺乏标准化处理流程 |

**市场缺口**：现有工具多为「关键词过滤」或「简单情感分析」，无法理解语境与被动攻击；缺乏「分类 + 回复建议 + 批量处理」的一体化解决方案。

### 9.2 解决方案 (The Solution)

**产品定位**：Comment Moderator Copilot = AI 驱动的评论审核与回复助手，专为 YouTube 创作者设计。

**核心能力**：

1. 智能分类：Positive、Neutral、PA、Hostile、Spam，并给出置信度
2. 置信度驱动分流：≥80 自动处理，<80 人工复核，减少无效人工介入
3. 批量处理：筛选 → 勾选 → 一键通过/拒绝/黑名单
4. 回复建议：针对 PA 等复杂评论，提供降温式回复模板
5. 黑名单与用户画像：识别 troll、spammer，支持风险评分与导入导出

### 9.3 差异化亮点

| 维度 | 我们 | 传统工具 |
|------|------|---------|
| **分类粒度** | 细粒度（含 PA、Off-Topic） | 粗粒度（正/负/中性） |
| **置信度** | 显式置信度 + 自动/人工分流 | 无或隐式 |
| **批量处理** | 筛选 + 全选 + 批量动作 | 多为逐条操作 |
| **回复能力** | AI 生成降温式回复 | 无或简单模板 |
| **反馈闭环** | 用户纠正 → Prompt/RAG 优化 | 无 |

### 9.4 团队亮点

| 角色 | 能力 |
|------|------|
| **产品** | 产品管理、PRD 编写、优先级设定、成功指标定义 |
| **设计** | 仪表盘设计、交互流程、原型与截图 |
| **AI/算法** | 置信度评分、自动处理与人工复核逻辑、模型准确性反馈 |
| **工程** | 批量处理、黑名单逻辑、反馈闭环实现 |
| **市场** | 投资人沟通、差异化陈述、融资材料准备 |

### 9.5 一句话总结

> **Comment Moderator Copilot** 用 AI 理解评论语境、用置信度分流减少无效人工、用批量处理提升效率，让创作者把时间花在内容上，而不是逐条审核评论。

---

## 十、附录：设计参考与数据

### 10.1 参考文档

- **仪表盘设计**：`dashboard_design.md`
- **原型规范**：`LOVABLE_PROTOTYPE_SPEC.md`
- **AI 反馈闭环**：`ai_feedback_loop.md`
- **分类 Prompt**：`prompts.md`、`prompts.json`

### 10.2 Mock 数据（Comments 表）

```json
[
  {"id": 1, "text": "finally a good explanation that doesnt hide confusion behind jargon thanks", "category": "Positive", "confidence": 95, "action": "Reply or Ignore", "tag": "unknown", "status": "auto_replied"},
  {"id": 2, "text": "what camera do you use for these videos", "category": "Neutral", "confidence": 97, "action": "Reply", "tag": "new_visitor", "status": "auto_replied"},
  {"id": 3, "text": "Great video but could be shorter lol", "category": "Passive-Aggressive", "confidence": 72, "action": "Reply (De-escalate)", "tag": "unknown", "status": "human_review"},
  {"id": 4, "text": "you're stupid and this content is garbage", "category": "Hostile", "confidence": 98, "action": "Hide", "tag": "troll", "status": "auto_hidden"},
  {"id": 5, "text": "CHECK OUT MY CHANNEL www.spam.com", "category": "Spam", "confidence": 99, "action": "Report", "tag": "spammer", "status": "auto_reported"},
  {"id": 6, "text": "nice video keep it up", "category": "Positive", "confidence": 78, "action": "Reply or Ignore", "tag": "unknown", "status": "human_review"},
  {"id": 7, "text": "i dont understand this at all can you explain more clearly", "category": "Neutral", "confidence": 85, "action": "Reply", "tag": "constructive_critic", "status": "auto_replied"},
  {"id": 8, "text": "Another video about this topic? Haven't you covered this already?", "category": "Passive-Aggressive", "confidence": 65, "action": "Reply (De-escalate)", "tag": "unknown", "status": "human_review"},
  {"id": 9, "text": "This motivates me so much, thank you!", "category": "Positive", "confidence": 96, "action": "Reply or Ignore", "tag": "loyal_fan", "status": "auto_replied"},
  {"id": 10, "text": "10 years later giant monopoly but with real houses", "category": "Neutral", "confidence": 68, "action": "Reply", "tag": "unknown", "status": "human_review"}
]
```

### 10.3 分类与动作映射（Prompt 逻辑）

| 分类 | 推荐动作 |
|------|---------|
| Positive | Reply or Ignore |
| Neutral | Reply |
| Passive-Aggressive | Reply (De-escalate) |
| Hostile | Hide |
| Spam | Report |
| Off-Topic | Reply or Ignore |

---

*PRD v1.0 — 2026-02-19*
