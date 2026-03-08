# Dashboard 设计文档: Comment Moderator Copilot

> AI 分类准确度、用户分析、内容传播、监控与黑名单系统的完整指标设计
>
> **置信度与处理路径**（详见 PRD.md）：≥80 自动处理 | 50–79 AI 复核队列 | <50 人工复核

---

## 📐 Dashboard 总体结构

```
┌─────────────────────────────────────────────────────────────────┐
│                    Comment Moderator Dashboard                   │
├─────────────┬──────────────┬──────────────┬────────────────────┤
│  Overview   │  Comments    │   Users      │   AI Performance   │
│  (总览)     │  (评论分析)   │  (用户分析)   │   (AI 性能)        │
└─────────────┴──────────────┴──────────────┴────────────────────┘
```

### 四大模块

| 模块 | 核心功能 | 目标用户 |
|------|---------|---------|
| **Overview** | 全局概览, 关键指标, 告警 | 创作者日常查看 |
| **Comments** | 评论分类分析, 趋势, 筛选 | 创作者内容优化 |
| **Users** | 用户画像, 行为分析, 黑名单 | 创作者社区管理 |
| **AI Performance** | AI 准确率, 校准, 改进跟踪 | 产品团队优化 |

---

## 📊 模块 1: Overview (总览)

### 1.1 关键指标卡片 (KPI Cards)

```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ 今日新评论    │ │ AI 处理率     │ │ 需要处理      │ │ 用户满意度    │
│    147       │ │   82%        │ │    26         │ │   87%        │
│  ↑12% vs 昨天│ │  ↑5% vs 上周 │ │  ↓8% vs 昨天 │ │  →0% vs 上周 │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
```

| 指标名 | 定义 | 计算公式 |
|--------|------|---------|
| **今日新评论** | 今天收到的评论总数 | COUNT(comments WHERE date = today) |
| **AI 处理率** | AI 自动处理的比例 | auto_processed / total_comments * 100% |
| **需要处理** | 等待人工审核的评论数 | COUNT(status = 'human_review') |
| **用户满意度** | 用户确认 AI 分类正确的比例 | confirmed_correct / (confirmed + corrected) * 100% |

### 1.2 实时处理流 (Live Processing Stream)

```
┌─────────────────────────────────────────────────────────┐
│  实时评论流                                              │
│                                                         │
│  🟢 14:32 "Great video!" → Positive (97) → Auto-replied │
│  🟠 14:31 "Could be shorter" → PA (72) → 需人工        │
│  🟢 14:30 "What mic?" → Neutral (95) → Auto-replied     │
│  🔴 14:28 "This sucks" → Hostile (91) → Auto-hidden     │
│  🟠 14:25 "Interesting take..." → PA? (55) → Human Q    │
└─────────────────────────────────────────────────────────┘
```

### 1.3 处理漏斗 (Processing Funnel)

```
总评论 (147)
  │
  ├── 🟢 Auto-Processed (89, 61%) — 置信度≥80 自动处理（含自动回复）
  │     ├── Auto-Replied: 72
  │     ├── Auto-Hidden: 12  
  │     └── Auto-Reported: 5
  │
  └── 🟠 Human Review Queue (58, 39%) — 置信度<80 需人工
        ├── Processed: 32
        └── Pending: 26

注：不展示 AI Review Queue（Approved/Edited & Sent/Pending）等中间态
```

---

## 📊 模块 2: Comments (评论分析)

### 2.1 按类型分析 (Comments by Type)

#### 分类分布饼图

```
┌────────────────────────────────────────┐
│    评论分类分布 (本周)                   │
│                                        │
│    Positive     ████████████  58%      │
│    Neutral      ██████       22%      │
│    PA           ████         14%      │
│    Hostile      █             3%      │
│    Spam         █             2%      │
│    Off-Topic    ░             1%      │
└────────────────────────────────────────┘
```

#### 分类趋势折线图

```
分类数量随时间变化 (过去30天)
  │
  │    Positive ─── 稳定上升
  │    Neutral ─── 平稳
  │    PA ─── 某些视频后激增
  │    Hostile ─── 偶发尖峰
  │
  └────────────────────────────────→ 时间
```

### 2.2 按日期分析 (Comments by Date)

| 维度 | 细分 | 用途 |
|------|------|------|
| **日视图** | 每小时评论数 | 找到高峰时段 |
| **周视图** | 每日评论数 + 类型 | 找到活跃日 |
| **月视图** | 每周趋势 | 长期增长分析 |
| **视频视图** | 按视频分组 | 找到争议视频 |

#### 关键指标

| 指标 | 定义 | Segment |
|------|------|---------|
| **日均评论数** | 每日平均评论 | by channel, by video |
| **高峰时段** | 评论最多的时间段 | by hour, by day |
| **评论增长率** | 本周 vs 上周 增长% | by category |
| **PA/Hostile 占比趋势** | 负面评论占比随时间变化 | by date |
| **回复率** | 创作者回复 / 总评论 | by date, by video |

### 2.3 按用户分析 (Comments by User)

```
┌──────────────────────────────────────────────────────────┐
│  Top Commenters (本月)                                    │
│                                                          │
│  #  用户名        评论数  类型分布          标签           │
│  1  @TechFan99    32    ████████ (94% Pos)  loyal_fan    │
│  2  @CuriousMind  28    ██████░░ (78% Neu)  new_visitor  │
│  3  @HaterXYZ     15    ░░░░████ (80% Hos)  troll ⚠️     │
│  4  @CoolVibes    12    ████████ (100% Pos) loyal_fan    │
│  5  @SkepticJ     10    ██░░░░░░ (60% PA)   critic       │
└──────────────────────────────────────────────────────────┘
```

### 2.4 Filters (筛选器)

评论列表页面的筛选功能：

```
┌─────────────────────────────────────────────────────────┐
│  Filters:                                                │
│                                                         │
│  Category: [All ▼] [Positive] [Neutral] [PA] [Hostile]  │
│  Confidence: [All ▼] [90+] [70-89] [50-69] [<50]       │
│  Status: [All ▼] [Pending] [Auto-processed] [Reviewed]  │
│  Date: [Last 7 days ▼]  From: [____] To: [____]        │
│  User Tag: [All ▼] [loyal_fan] [troll] [spammer]        │
│  Keyword: [________________] [Search]                    │
│                                                         │
│  [Apply Filters]  [Reset]  [Save as preset]             │
└─────────────────────────────────────────────────────────┘
```

### 2.5 内容传播精细化 (Content Spread)

#### 回复高亮 (Reply Highlight)

当 AI 生成的回复被创作者发布后，追踪其效果：

```
┌──────────────────────────────────────────────────────────┐
│  Reply Performance Tracker                               │
│                                                          │
│  评论: "Great video but could be shorter"                │
│  AI 回复: "Thanks for watching! I hear you on pacing..." │
│  状态: ✅ Published                                      │
│                                                          │
│  📊 Reply Impact:                                        │
│  ├── 👍 Reply likes: 12                                  │
│  ├── 💬 Conversation continued: Yes (3 follow-ups)       │
│  ├── 😊 Sentiment shift: Negative → Neutral/Positive     │
│  └── 🎯 De-escalation success: ✅                        │
│                                                          │
│  [View thread] [Highlight in video comments]             │
└──────────────────────────────────────────────────────────┘
```

#### 传播指标

| 指标 | 定义 | 用途 |
|------|------|------|
| **回复互动率** | 回复获得 like/reply 的比例 | 评估回复质量 |
| **情感转向率** | 负面→正面 的对话比例 | 评估降温效果 |
| **对话延续率** | 引发进一步讨论的比例 | 评估社区活跃度 |
| **沉默率** | 创作者回复后对方不再评论 | 可能是好事也可能是坏事 |
| **高亮回复转化** | 被其他用户看到的回复比例 | 内容传播效果 |

---

## 📊 模块 3: Users (用户分析)

### 3.1 用户分类 (User Segments)

#### Segment 1: 按活跃度分 (By Activity)

| 级别 | 定义 | 对应操作 |
|------|------|---------|
| **Super Active** | 30+ 评论/月 | 重点关注，可能是铁粉或 troll |
| **Active** | 10-29 评论/月 | 常规互动用户 |
| **Occasional** | 3-9 评论/月 | 偶尔参与的用户 |
| **Lurker** | 1-2 评论/月 | 几乎不评论 |
| **New** | 首次评论 | 欢迎互动 |

#### Segment 2: 按行为标签分 (By Behavior)

```
┌──────────────────────────────────────────────────────────┐
│  用户行为分布                                              │
│                                                          │
│  🌟 Loyal Fans (铁粉)          ████████████  45%         │
│     定义: 80%+ 正面评论，频繁互动                          │
│     操作: 优先回复，VIP 标记                               │
│                                                          │
│  🔍 Constructive Critics       █████████    28%          │
│     定义: 中性+建设性反馈为主                              │
│     操作: 认真对待建议，邀请对话                           │
│                                                          │
│  😐 Casual Viewers             ████████     22%          │
│     定义: 偶尔评论，无明显模式                             │
│     操作: 标准处理                                        │
│                                                          │
│  ⚠️ Trolls (搞事的人)          ██            3%          │
│     定义: 50%+ 负面/攻击性评论                            │
│     操作: 监控，考虑黑名单                                 │
│                                                          │
│  🤖 Spammers                   █             2%          │
│     定义: 重复/推广性评论                                  │
│     操作: 自动拉黑                                        │
└──────────────────────────────────────────────────────────┘
```

#### Segment 3: 按地区分 (By Region)

| 维度 | 数据来源 | 用途 |
|------|---------|------|
| **语言检测** | 评论文本 NLP 分析 | 估算用户语言/地区 |
| **时区推断** | 评论发布时间模式 | 估算用户时区 |
| **YouTube API** | 用户公开信息 | 精确地区数据 |

### 3.2 铁粉检测 (Loyal Fan Detection)

```python
def detect_loyal_fan(user_profile):
    """
    铁粉检测算法
    """
    score = 0
    
    # 评论频率 (0-30分)
    if user_profile.comments_per_month >= 10:
        score += 30
    elif user_profile.comments_per_month >= 5:
        score += 20
    elif user_profile.comments_per_month >= 2:
        score += 10
    
    # 正面评论比例 (0-30分)
    positive_ratio = user_profile.positive_count / user_profile.total_comments
    score += int(positive_ratio * 30)
    
    # 持续时间 (0-20分)
    months_active = (now - user_profile.first_seen).months
    if months_active >= 6:
        score += 20
    elif months_active >= 3:
        score += 15
    elif months_active >= 1:
        score += 10
    
    # 互动深度 (0-20分)
    if user_profile.has_replied_to_creator:
        score += 10
    if user_profile.uses_channel_specific_language:
        score += 10
    
    return {
        "is_loyal_fan": score >= 60,
        "fan_score": score,
        "label": "loyal_fan" if score >= 60 else "regular"
    }
```

### 3.3 Troll 检测 (Troublemaker Detection)

```python
def detect_troll(user_profile):
    """
    搞事用户检测算法
    """
    risk_score = 0
    flags = []
    
    # 负面评论比例 (0-40分)
    negative_ratio = (
        user_profile.hostile_count + user_profile.pa_count
    ) / user_profile.total_comments
    risk_score += int(negative_ratio * 40)
    if negative_ratio > 0.5:
        flags.append("majority_negative")
    
    # 攻击性评论频率 (0-30分)
    if user_profile.hostile_count >= 5:
        risk_score += 30
        flags.append("frequent_hostile")
    elif user_profile.hostile_count >= 2:
        risk_score += 15
    
    # 被隐藏/举报的评论 (0-20分)
    hidden_ratio = user_profile.hidden_count / user_profile.total_comments
    risk_score += int(hidden_ratio * 20)
    if hidden_ratio > 0.3:
        flags.append("frequently_hidden")
    
    # 短期激增 (0-10分)
    if user_profile.comments_last_24h > 10:
        risk_score += 10
        flags.append("comment_spam_burst")
    
    return {
        "is_troll": risk_score >= 50,
        "risk_score": risk_score,
        "flags": flags,
        "recommendation": "blacklist" if risk_score >= 80 
                          else "monitor" if risk_score >= 50 
                          else "normal"
    }
```

### 3.4 黑名单系统 (Blacklist)

```
┌──────────────────────────────────────────────────────────┐
│  黑名单管理                                               │
│                                                          │
│  ┌─────────────────────────────────────────────────┐     │
│  │ 自动黑名单规则                                    │     │
│  │ ☑ Risk score >= 80 → 自动拉黑                    │     │
│  │ ☑ 3+ Hostile 评论在24h内 → 自动拉黑              │     │
│  │ ☑ 被举报 Spam 5+ 次 → 自动拉黑                   │     │
│  │ ☐ 自定义规则: [____________________]              │     │
│  └─────────────────────────────────────────────────┘     │
│                                                          │
│  黑名单用户列表:                                          │
│  ┌──────────────────────────────────────────────────┐    │
│  │ 用户名      加入时间     原因        操作          │    │
│  │ @HaterXYZ   2026-02-10  auto_risk   [解除] [详情] │    │
│  │ @SpamBot1   2026-02-08  auto_spam   [解除] [详情] │    │
│  │ @ToxicUser  2026-02-05  manual      [解除] [详情] │    │
│  └──────────────────────────────────────────────────┘    │
│                                                          │
│  黑名单用户的评论 → 自动隐藏，不消耗 AI 处理配额          │
│                                                          │
│  [导出黑名单] [批量导入] [设置规则]                       │
└──────────────────────────────────────────────────────────┘
```

### 3.5 用户详情页

```
┌──────────────────────────────────────────────────────────┐
│  用户详情: @TechFan99                                     │
│                                                          │
│  📊 基础信息                                              │
│  ├── 行为标签: 🌟 Loyal Fan (score: 85/100)              │
│  ├── 总评论数: 67                                        │
│  ├── 首次评论: 2025-08-15                                │
│  ├── 最近评论: 2026-02-11                                │
│  └── 推测地区: North America (English, UTC-5)            │
│                                                          │
│  📈 评论分布                                              │
│  ├── Positive:    58 (87%) ████████████████              │
│  ├── Neutral:      6 ( 9%) ██                            │
│  ├── PA:           3 ( 4%) █                             │
│  └── Hostile:      0 ( 0%)                               │
│                                                          │
│  📅 活跃度                                                │
│  ├── 月均评论: 8.4                                       │
│  ├── 最活跃日: 周六                                       │
│  └── 最活跃时段: 20:00-22:00                             │
│                                                          │
│  💬 最近评论 (Last 5):                                    │
│  ├── "Love this series!" (Positive, 95)                  │
│  ├── "Can you cover topic X?" (Neutral, 92)              │
│  ├── "Thanks for the tutorial!" (Positive, 97)           │
│  ├── "Audio could be better" (PA, 65)                    │
│  └── "Best channel for this!" (Positive, 96)             │
│                                                          │
│  [标记为 VIP] [加入黑名单] [查看所有评论] [导出]           │
└──────────────────────────────────────────────────────────┘
```

---

## 📊 模块 4: AI Performance (AI 性能)

### 4.1 AI 分类准确度 (Classification Accuracy)

```
┌──────────────────────────────────────────────────────────┐
│  AI 分类准确度                                            │
│                                                          │
│  Overall Accuracy: 84.2%  (↑4.2% vs 上月)               │
│                                                          │
│  By Category:                                            │
│  ├── Positive:     92% ████████████████████              │
│  ├── Neutral:      88% █████████████████                 │
│  ├── Hostile:      95% ███████████████████               │
│  ├── Spam:         97% ████████████████████              │
│  ├── PA:           72% ██████████████                    │
│  └── Off-Topic:    80% ████████████████                  │
│                                                          │
│  By Confidence Tier:                                     │
│  ├── 90-100:  96.5% accuracy (612 comments)              │
│  ├── 70-89:   83.2% accuracy (289 comments)              │
│  ├── 50-69:   64.8% accuracy (87 comments)               │
│  └── 0-49:    42.1% accuracy (19 comments)               │
└──────────────────────────────────────────────────────────┘
```

### 4.2 User-Friendly 百分比

**定义**: 用户认为 AI 的分类/回复建议"有用"的比例

```
┌──────────────────────────────────────────────────────────┐
│  User-Friendly Score                                     │
│                                                          │
│  综合评分: 87% 👍                                        │
│                                                          │
│  细分:                                                    │
│  ├── 分类建议接受率:     89%                              │
│  │   (用户未修改 AI 分类的比例)                            │
│  ├── 回复建议接受率:     78%                              │
│  │   (用户直接使用或仅微调 AI 回复的比例)                  │
│  ├── 一键处理使用率:     65%                              │
│  │   (使用 batch auto-process 的比例)                     │
│  ├── Auto-Process 撤销率: 2.3%                           │
│  │   (自动处理后被用户撤销的比例)                          │
│  └── 处理速度提升:       3.2x                            │
│      (使用 AI 后的处理速度 vs 纯手动)                     │
│                                                          │
│  趋势: 过去 30 天                                        │
│  ┌──────────────────────────────────┐                    │
│  │  89% ──── 87% ──── 87% → stable │                    │
│  └──────────────────────────────────┘                    │
└──────────────────────────────────────────────────────────┘
```

### 4.3 混淆矩阵 (Confusion Matrix)

```
                    AI 预测
              Pos   Neu   PA    Hos   Spam
实际  Pos     584   32    8     0     0
      Neu     12    176   10    0     2
      PA      5     8     98    3     0
      Hos     0     0     2     45    1
      Spam    0     1     0     0     97
```

### 4.4 错误模式追踪

```
┌──────────────────────────────────────────────────────────┐
│  Top Error Patterns (本月)                                │
│                                                          │
│  1. PA → Neutral (误判为中性)        18次  ████████      │
│     常见触发: 隐性讽刺, 长评论                            │
│                                                          │
│  2. Positive → Neutral (弱正面遗漏)  12次  ██████        │
│     常见触发: "nice", "cool" 等弱正面词                   │
│                                                          │
│  3. Neutral → PA ("but" 误触发)       8次  ████          │
│     常见触发: 使用 "but" 做对比而非批评                    │
│                                                          │
│  4. Non-English errors               5次  ███            │
│     常见触发: 西班牙语, 葡萄牙语正面词                    │
│                                                          │
│  [查看详情] [导出错误日志] [创建训练案例]                  │
└──────────────────────────────────────────────────────────┘
```

### 4.5 Confidence 校准图

```
  实际
  准确率
  100%│         ╱
     │       ╱
  80%│     ╱
     │   ╱         理想校准线 (y=x)
  60%│ ╱            ── 实际校准
     │╱
  40%│
     └────────────────────→
     0    20   40   60   80  100
              AI Confidence Score
              
  解读: 
  - 线在上方 → AI 过于保守 (实际比它认为的更准)
  - 线在下方 → AI 过于自信 (实际比它认为的更差)
  - 理想状态 → 线贴近对角线
```

---

## 📏 完整指标定义 (Metrics Definitions)

### A. 评论指标 (Comment Metrics)

| 指标 ID | 指标名 | 定义 | 公式 | 粒度 |
|---------|--------|------|------|------|
| C-001 | 总评论数 | 期间内收到的评论总数 | COUNT(comments) | daily/weekly/monthly |
| C-002 | 分类分布 | 各分类的评论占比 | COUNT(category=X) / total | daily |
| C-003 | PA 占比趋势 | 被动攻击评论的占比变化 | PA_count / total 随时间 | weekly |
| C-004 | 平均 Confidence | AI 分类的平均置信度 | AVG(confidence_score) | daily |
| C-005 | 回复生成数 | AI 生成的回复总数 | COUNT(replies_generated) | daily |
| C-006 | 回复发布率 | 生成的回复被发布的比例 | published / generated | weekly |
| C-007 | 处理时间 | 评论从到达到处理完毕的时间 | AVG(processed_at - created_at) | daily |
| C-008 | 待处理积压 | 当前未处理的评论数 | COUNT(status='pending') | realtime |

### B. 用户指标 (User Metrics)

| 指标 ID | 指标名 | 定义 | 公式 | 粒度 |
|---------|--------|------|------|------|
| U-001 | 活跃用户数 | 有评论的独立用户数 | COUNT(DISTINCT user_id) | weekly |
| U-002 | 铁粉数量 | 标记为 loyal_fan 的用户数 | COUNT(tag='loyal_fan') | monthly |
| U-003 | Troll 数量 | 标记为 troll 的用户数 | COUNT(tag='troll') | monthly |
| U-004 | 黑名单用户数 | 被拉黑的用户数 | COUNT(is_blacklisted=true) | realtime |
| U-005 | 新用户占比 | 首次评论用户的比例 | new_users / total_users | weekly |
| U-006 | 用户留存率 | 本月有评论 & 上月也有评论 | returning / last_month_active | monthly |
| U-007 | 用户情感趋势 | 单个用户的情感变化 | 正面比例随时间变化 | per-user |

### C. AI 性能指标 (AI Performance Metrics)

| 指标 ID | 指标名 | 定义 | 公式 | 目标 |
|---------|--------|------|------|------|
| A-001 | 分类准确率 | AI 分类正确的比例 | correct / total | ≥ 85% |
| A-002 | Auto-Process 准确率 | 自动处理中正确的比例 | auto_correct / auto_total | ≥ 95% |
| A-003 | False Negative Rate | 漏判 Hostile 的比例 | missed_hostile / total_hostile | < 3% |
| A-004 | 用户纠正率 | 用户修改 AI 分类的比例 | corrected / total | < 15% |
| A-005 | Confidence 校准误差 | 预测 confidence vs 实际准确率的偏差 | MAE(predicted, actual) | < 10% |
| A-006 | 回复接受率 | AI 回复被直接采用的比例 | accepted / suggested | ≥ 70% |
| A-007 | 处理效率提升 | AI 辅助 vs 手动处理的速度比 | manual_time / ai_time | ≥ 3x |
| A-008 | User-Friendly Score | 综合用户满意度 | weighted avg of A-001,004,006 | ≥ 85% |

### D. 业务指标 (Business Metrics)

| 指标 ID | 指标名 | 定义 | 粒度 |
|---------|--------|------|------|
| B-001 | 创作者时间节省 | 使用 AI 后每日节省的审核时间 | weekly |
| B-002 | 社区健康分数 | Positive/(PA+Hostile) 比率 | monthly |
| B-003 | 互动质量分数 | 有意义回复 / 总回复 | monthly |
| B-004 | 降温成功率 | PA 评论被成功降温的比例 | monthly |

---

## 🔧 Segment Breakdown 细分维度

### 所有指标都可以按以下维度细分:

```
指标
├── By Comment Category (评论类型)
│   ├── Positive
│   ├── Neutral
│   ├── Passive-Aggressive
│   ├── Hostile
│   ├── Spam
│   └── Off-Topic
│
├── By User (用户维度)
│   ├── By Behavior Tag
│   │   ├── loyal_fan
│   │   ├── constructive_critic
│   │   ├── troll
│   │   ├── new_visitor
│   │   └── spammer
│   │
│   ├── By Activity Level
│   │   ├── Super Active (30+/月)
│   │   ├── Active (10-29/月)
│   │   ├── Occasional (3-9/月)
│   │   └── Lurker (1-2/月)
│   │
│   └── By Region (推断)
│       ├── North America
│       ├── Europe
│       ├── Asia
│       ├── Latin America
│       └── Other/Unknown
│
├── By Date (时间维度)
│   ├── Hourly
│   ├── Daily
│   ├── Weekly
│   └── Monthly
│
├── By Video
│   ├── By Video ID
│   ├── By Video Topic
│   └── By Video Age
│
└── By Confidence Tier
    ├── Very High (90-100)
    ├── High (70-89)
    ├── Medium (50-69)
    └── Low (0-49)
```

---

## 🎨 UI 布局建议

### 页面层级

```
Dashboard (首页)
├── Overview Tab (默认)
│   ├── KPI Cards (4个)
│   ├── Processing Funnel
│   ├── Live Stream (最近10条)
│   └── Quick Actions ("处理全部" 按钮)
│
├── Comments Tab
│   ├── Filters Bar
│   ├── Comments Table (可排序)
│   ├── Category Distribution Chart
│   ├── Trend Chart (时间序列)
│   └── Reply Performance Section
│
├── Users Tab
│   ├── User Segments Overview
│   ├── Top Users Table
│   ├── Behavior Distribution
│   ├── Blacklist Manager
│   └── User Detail Panel (侧边栏)
│
└── AI Performance Tab
    ├── Accuracy Overview
    ├── Confusion Matrix
    ├── Confidence Calibration Chart
    ├── Error Patterns
    └── Improvement History
```

