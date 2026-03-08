# AI 分类反馈闭环设计 (Feedback Loop)

> 当用户对 AI 的分类结果提出投诉/纠正时，系统如何学习和改进？

---

## 📐 核心架构

```
用户纠正 AI 分类
       ↓
┌──────────────────────┐
│  1. 记录纠正数据      │ → 存入 feedback_log
│  2. 分析错误模式      │ → 归类错误类型
│  3. 更新 Prompt       │ → 添加新 few-shot example
│  4. 更新 RAG 知识库   │ → 存入向量数据库
│  5. 重新测试          │ → 验证改进效果
└──────────────────────┘
       ↓
   AI 分类精度提升
```

---

## 🔄 反馈处理流程

### Step 1: 用户纠正分类

用户在 Dashboard 上看到 AI 的分类结果，如果不同意：

**操作选项：**
- 🔄 **修改分类**: 选择正确的类别（下拉菜单）
- 📝 **添加备注**: 解释为什么 AI 判断错误
- 👎 **标记"AI 判断不当"**: 简单的反对按钮
- ✅ **确认 AI 正确**: 正面反馈，强化学习

**数据记录格式：**
```json
{
  "feedback_id": "fb_20260211_001",
  "comment_id": "cmt_123",
  "comment_text": "This is actually pretty decent for a first try",
  "ai_classification": {
    "category": "Passive-Aggressive",
    "confidence_score": 62,
    "reasoning": "Contains 'actually' which often signals backhanded praise"
  },
  "user_correction": {
    "correct_category": "Positive",
    "user_note": "This is genuine encouragement, 'actually' here means 'surprisingly good'",
    "correction_timestamp": "2026-02-11T14:30:00Z"
  },
  "error_type": "false_positive_PA",
  "resolved": false
}
```

---

### Step 2: 错误模式分析

系统定期（每周/每100条反馈）分析错误模式：

#### 错误类型分类

| 错误代码 | 描述 | 示例 | 修复方式 |
|---------|------|------|---------|
| `FP_PA` | 误判为被动攻击 | "nice but different" → 被误判为PA | 优化 "but" 检测逻辑 |
| `FN_PA` | 漏判被动攻击 | 隐性讽刺未被识别 | 添加 few-shot example |
| `FP_HOSTILE` | 误判为敌意 | 激烈但非攻击性观点 | 区分 "强烈观点" vs "攻击" |
| `FN_HOSTILE` | 漏判敌意 | 隐晦的仇恨言论 | 扩展敌意词库 |
| `POS_NEU_SWAP` | 正面/中性互换 | "nice video" → 误判为中性 | 扩展弱正面词列表 |
| `LANG_ERROR` | 多语言识别错误 | 非英语正面词未识别 | 添加多语言支持 |
| `CONTEXT_MISS` | 缺乏上下文 | 需要看视频才能理解 | 降低 confidence, 标记人工 |
| `SARCASM_MISS` | 讽刺未识别 | "Great job breaking everything" | 添加讽刺模式 example |

#### 自动错误归类规则

```
IF ai_category == "Passive-Aggressive" AND correct_category == "Positive":
  error_type = "FP_PA"  // 过度敏感
  
IF ai_category == "Neutral" AND correct_category == "Passive-Aggressive":
  error_type = "FN_PA"  // 不够敏感

IF ai_category == "Neutral" AND correct_category == "Positive":
  error_type = "POS_NEU_SWAP"  // 正面词不够

IF confidence_score >= 90 AND ai_category != correct_category:
  error_type = "HIGH_CONF_ERROR"  // 严重问题！高置信度但判断错误
```

---

### Step 3: Prompt 更新策略

#### 策略 A: 添加 Few-Shot / Multi-Shot Examples

当同一错误模式出现 3+ 次时，将典型案例添加到 Prompt 中：

**模板：**
```
### ⚠️ AMBIGUOUS CASE: [错误类型描述]
Sometimes comments can be ambiguous. The following example shows a case where 
[describe the confusion]:

Comment: "[actual comment that was misclassified]"

❌ Common mistake: Classifying this as [wrong category] because [reason for confusion]
✅ Correct classification:
{
  "category": "[correct category]",
  "confidence_score": [appropriate score],
  "reasoning": "[explanation of why this is the correct category]",
  ...
}

Key learning: [What to look for to avoid this mistake]
```

**实际应用示例：**

```
### ⚠️ AMBIGUOUS CASE: "actually" does not always mean passive-aggressive

Sometimes comments can be ambiguous. The word "actually" can signal backhanded 
praise, BUT it can also be used genuinely to express surprise or appreciation.

Comment: "This is actually pretty decent for a first try"

❌ Common mistake: Classifying as Passive-Aggressive because "actually" often 
   implies "I didn't expect this to be good"
✅ Correct classification:
{
  "category": "Positive",
  "confidence_score": 65,
  "reasoning": "Despite using 'actually', the overall tone is encouraging and 
   supportive. The commenter is expressing genuine appreciation.",
  "alternative_category": "Passive-Aggressive",
  "alternative_score": 35
}

Key learning: Check the FULL sentence context. If the overall message is 
encouraging, "actually" is likely used for emphasis, not sarcasm.
```

#### 策略 B: 修改 Guidelines 规则

当错误模式是系统性的（不只是个别案例），修改分类规则：

**示例：** `FP_PA` 错误频繁 → 修改 "but" 检测逻辑

**Before:**
```
- Praise followed by "but..." with criticism → Passive-Aggressive
```

**After:**
```
- Praise followed by "but..." with CRITICISM → Passive-Aggressive
- Praise followed by "but..." with NEUTRAL comparison → Neutral  
- Praise followed by "but..." with CONSTRUCTIVE suggestion → Positive or Neutral
- Key: Check what comes AFTER "but" — is it negative/critical or neutral/helpful?
```

#### 策略 C: 调整 Confidence Score 校准

如果 AI 在某类评论上过度自信或过度不自信：

```
# 如果 error_type == "HIGH_CONF_ERROR" 频繁出现在某类评论：
# → 在 Guidelines 中添加:

For comments containing [pattern]:
  - Cap confidence_score at 75
  - Always provide alternative_category
  
# 示例：
For comments mixing praise with "but/however/although":
  - Cap confidence_score at 70
  - Always provide alternative between Positive and Passive-Aggressive
```

---

### Step 4: RAG 知识库更新

每条用户纠正都会被存入 RAG 向量数据库，用于未来的相似评论检索：

```json
{
  "vector_entry": {
    "text": "This is actually pretty decent for a first try",
    "correct_category": "Positive",
    "error_pattern": "actually_not_always_PA",
    "user_note": "Genuine encouragement despite 'actually'",
    "embedding": [0.12, -0.34, ...],
    "metadata": {
      "added_date": "2026-02-11",
      "source": "user_feedback",
      "feedback_id": "fb_20260211_001"
    }
  }
}
```

当新评论进入时，RAG 系统会：
1. **检索相似的历史纠正案例** (top-k = 3)
2. **注入到 Prompt context 中** 作为额外参考
3. **如果找到高度相似案例 (similarity > 0.85)**: 直接使用纠正后的分类

---

### Step 5: 验证改进效果

每次 Prompt 更新后，运行回归测试：

```
1. 用更新后的 Prompt 重新分类所有历史错误案例
2. 检查:
   - 之前的错误是否被修正？
   - 是否引入了新的错误？（回归问题）
   - 整体准确率是否提升？
3. 如果回归测试通过 → 部署新 Prompt
4. 如果引入新错误 → 回滚，重新调整
```

---

## 📊 Enterprise 级 Prompt 学习模式

### Multi-Shot Learning 最佳实践

| 方法 | 适用场景 | 示例数量 | 效果 |
|------|---------|---------|------|
| Zero-Shot | 首次部署，无案例 | 0 | 基础能力 |
| One-Shot | 单一明确的错误模式 | 1 | 快速修正 |
| Few-Shot (3-5) | 常见的模糊场景 | 3-5 | 推荐起点 |
| Multi-Shot (10+) | 复杂的边界场景 | 10+ | 企业级精度 |

### Prompt 结构分层

```
System Prompt
├── Core Instructions (固定)
│   ├── Categories 定义
│   ├── Actions 定义
│   └── Output Format
│
├── Few-Shot Examples (半固定, 定期更新)
│   ├── Clear cases (6个, 每类1个)
│   ├── Ambiguous cases (6-12个, 来自反馈闭环)
│   └── ⚠️ Common mistakes (3-5个, 来自高频错误)
│
├── RAG Context (动态注入)
│   ├── 相似历史纠正案例 (top-3)
│   └── 用户/频道特定偏好
│
└── User Preferences (可选, 频道级)
    ├── 创作者对模糊评论的偏好（宽松/严格）
    ├── 品牌语气设定
    └── 特定词汇的解读规则
```

### 渐进式学习流程

```
Week 1-2: Zero-shot / Few-shot (6 examples)
  → 收集反馈，识别错误模式
  
Week 3-4: Few-shot + Ambiguous cases (12 examples)
  → 添加用户纠正的模糊案例
  
Month 2: Multi-shot + RAG (20+ examples + vector DB)
  → 建立 RAG 检索，动态注入相关案例
  
Month 3+: Full feedback loop + Auto-calibration
  → 系统自动检测错误模式
  → 建议 Prompt 更新
  → 人工审核后部署
```

---

## 🛠️ 用户投诉后的具体修改步骤

### 场景 1: 用户说 "这条不应该是被动攻击"

```
1. 查看评论原文和 AI 的分类理由
2. 判断 AI 的分类理由是否合理
3. 如果 AI 错了:
   a. 记录到 feedback_log (error_type: FP_PA)
   b. 分析该评论的特征: 哪个词/模式触发了误判?
   c. 在 Prompt 中添加一个 "⚠️ AMBIGUOUS CASE" 示例
   d. 运行回归测试
4. 如果 AI 对了但用户不同意:
   a. 记录到 feedback_log (tagged as "subjective_disagreement")
   b. 检查是否有多个用户都不同意
   c. 如果 3+ 用户都不同意 → 重新评估分类标准
```

### 场景 2: 用户说 "为什么 AI 没有检测到这是攻击性评论"

```
1. 查看评论原文
2. 分析为什么 AI 未能识别:
   a. 是否使用了隐晦的攻击性语言？ → 添加到词库
   b. 是否依赖文化/方言理解？ → 添加文化敏感词
   c. 是否需要上下文？ → 降低 confidence, 标注为需要人工
3. 创建一个新的 few-shot example:
   "### ⚠️ AMBIGUOUS CASE: Hidden hostility"
4. 测试更新后的 Prompt 是否能捕获类似评论
```

### 场景 3: 用户说 "AI 的回复不合适"

```
1. 查看原始评论 + AI 生成的回复
2. 判断问题所在:
   a. 语气不对？→ 调整 Reply Prompt 的语气说明
   b. 内容不准确？→ 需要更多上下文（RAG）
   c. 太长/太短？→ 调整字数范围
   d. 不够个性化？→ 添加创作者品牌语气设定
3. 将案例添加到 Reply Generation 的 examples 中
4. 标记创作者的偏好（用于未来回复生成）
```

---

## 📈 反馈闭环指标追踪

| 指标 | 定义 | 目标 |
|------|------|------|
| **用户纠正率** | 被用户纠正的分类 / 总分类数 | < 15% |
| **高置信度错误率** | score>=90 但被纠正的 / 总 auto-process | < 3% |
| **Prompt 更新频率** | 每月 Prompt 更新次数 | 2-4次 |
| **修正后回归率** | Prompt 更新后引入新错误的比例 | < 5% |
| **用户满意度** | 用户确认 AI 分类正确的比例 | > 85% |
| **反馈响应时间** | 从收到反馈到 Prompt 更新的时间 | < 1周 |

---

## 🔐 安全与边界

### 什么可以自动学习
- 新的模糊案例添加到 RAG
- Confidence score 校准
- 新的正面/中性词汇扩展

### 什么需要人工审核后学习
- 修改分类定义或边界
- 添加/删除 Few-Shot Examples
- 修改 Auto-Processing 阈值
- 涉及安全的分类变更（Hostile 检测规则）

### 什么永远不学习
- 用户要求降低安全标准（如 "不要标记仇恨言论"）
- 单个用户的明显错误纠正（需要多人确认）
- 违反平台政策的分类偏好

