# RAG 架构设计: Comment Moderator Copilot

> RAG (Retrieval-Augmented Generation) + Prompt Engineering + Model Selection 的完整整合方案

---

## 📐 整体架构

```
                        ┌─────────────────────┐
                        │   YouTube Comment    │
                        │   (新评论输入)        │
                        └──────────┬──────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │     Preprocessing Layer      │
                    │  (清洗, 语言检测, 去重)       │
                    └──────────────┬──────────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                    │
    ┌─────────▼─────────┐  ┌──────▼──────┐  ┌─────────▼─────────┐
    │    RAG Retrieval   │  │   Prompt    │  │   User Context    │
    │    (知识检索)       │  │  Template   │  │   (用户画像)       │
    │                    │  │  (提示词)    │  │                    │
    │  • 相似评论案例     │  │  • System   │  │  • 用户历史行为    │
    │  • 反馈纠正记录     │  │  • Few-shot │  │  • 频道偏好设定    │
    │  • 频道风格参考     │  │  • Rules    │  │  • 用户标签        │
    └─────────┬─────────┘  └──────┬──────┘  └─────────┬─────────┘
              │                    │                    │
              └────────────────────┼────────────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │      Context Assembly        │
                    │    (上下文组装引擎)           │
                    │                              │
                    │  Prompt + RAG结果 + 用户画像   │
                    └──────────────┬──────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │       LLM Inference          │
                    │    (大模型推理)               │
                    │                              │
                    │  Claude / GPT / Gemini       │
                    └──────────────┬──────────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │     Post-Processing          │
                    │   (后处理 + 置信度校验)       │
                    │                              │
                    │  • JSON 格式验证             │
                    │  • Confidence 校准           │
                    │  • Auto-process 决策         │
                    └──────────────┬──────────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                    │
    ┌─────────▼─────────┐  ┌──────▼──────┐  ┌─────────▼─────────┐
    │   Auto-Process     │  │  AI Review  │  │  Human Review     │
    │   (自动处理)       │  │  Queue      │  │  Queue            │
    │   score >= 90      │  │  70-89      │  │  < 70             │
    └───────────────────┘  └─────────────┘  └───────────────────┘
```

---

## 🗄️ RAG 知识库设计

### 知识库 1: 评论案例库 (Comment Examples DB)

**用途**: 存储已标注的评论案例，用于相似评论检索

```json
{
  "collection": "comment_examples",
  "schema": {
    "id": "string",
    "comment_text": "string",
    "embedding": "vector[1536]",
    "category": "string",
    "confidence": "int",
    "action": "string",
    "reasoning": "string",
    "source": "enum[initial_labeling, user_feedback, test_case]",
    "is_ambiguous": "boolean",
    "error_pattern": "string | null",
    "created_at": "datetime",
    "updated_at": "datetime"
  },
  "indexes": ["category", "source", "is_ambiguous"],
  "target_size": "500-2000 entries"
}
```

**数据来源**:
- 初始 100 条标注数据 → 导入
- 用户反馈纠正案例 → 持续添加
- 测试用例 → 导入
- 人工筛选的边界案例 → 定期添加

### 知识库 2: 反馈纠正库 (Feedback Corrections DB)

**用途**: 存储用户对 AI 分类的纠正记录

```json
{
  "collection": "feedback_corrections",
  "schema": {
    "id": "string",
    "comment_text": "string",
    "embedding": "vector[1536]",
    "ai_category": "string",
    "ai_confidence": "int",
    "correct_category": "string",
    "error_type": "string",
    "user_note": "string | null",
    "correction_count": "int",
    "created_at": "datetime"
  }
}
```

### 知识库 3: 频道风格库 (Channel Style DB)

**用途**: 存储不同创作者的回复风格和偏好

```json
{
  "collection": "channel_styles",
  "schema": {
    "channel_id": "string",
    "creator_name": "string",
    "brand_voice": "string",
    "reply_examples": ["string"],
    "emoji_preference": "enum[none, minimal, frequent]",
    "tone": "enum[formal, casual, humorous, professional]",
    "sensitivity_level": "enum[strict, moderate, lenient]",
    "custom_rules": ["string"],
    "blacklisted_users": ["string"],
    "vip_users": ["string"]
  }
}
```

### 知识库 4: 用户行为库 (User Behavior DB)

**用途**: 追踪评论者的行为模式

```json
{
  "collection": "user_profiles",
  "schema": {
    "user_id": "string",
    "username": "string",
    "total_comments": "int",
    "category_distribution": {
      "positive": "int",
      "neutral": "int",
      "passive_aggressive": "int",
      "hostile": "int",
      "spam": "int"
    },
    "behavior_tag": "enum[loyal_fan, constructive_critic, troll, new_visitor, spammer]",
    "risk_score": "int (0-100)",
    "is_blacklisted": "boolean",
    "first_seen": "datetime",
    "last_seen": "datetime",
    "region": "string | null"
  }
}
```

---

## 🔍 RAG 检索流程

### 检索策略

```python
# 伪代码: RAG 检索流程

def retrieve_context(new_comment: str, channel_id: str) -> dict:
    """
    为新评论检索相关的 RAG 上下文
    """
    # 1. 生成评论的向量嵌入
    embedding = embed(new_comment)  # OpenAI text-embedding-3-small
    
    # 2. 检索相似的已标注案例 (top-3)
    similar_examples = comment_examples_db.search(
        vector=embedding,
        top_k=3,
        min_similarity=0.75,
        filter={"is_ambiguous": True}  # 优先检索模糊案例
    )
    
    # 3. 检索相似的纠正记录 (top-2)
    similar_corrections = feedback_corrections_db.search(
        vector=embedding,
        top_k=2,
        min_similarity=0.80  # 高阈值，只检索高度相似的纠正
    )
    
    # 4. 获取频道风格
    channel_style = channel_styles_db.get(channel_id)
    
    # 5. 检索评论者的历史行为 (if available)
    user_profile = user_profiles_db.get(comment.user_id)
    
    return {
        "similar_examples": similar_examples,
        "corrections": similar_corrections,
        "channel_style": channel_style,
        "user_profile": user_profile
    }
```

### 上下文组装

```python
def assemble_prompt(
    system_prompt: str,
    new_comment: str,
    rag_context: dict
) -> str:
    """
    将 System Prompt + RAG 检索结果 + 新评论 组装成完整 Prompt
    """
    
    prompt = system_prompt  # 基础 System Prompt (V2.0)
    
    # 注入 RAG 检索到的相似案例
    if rag_context["similar_examples"]:
        prompt += "\n\n## Relevant Historical Cases (from RAG):\n"
        for ex in rag_context["similar_examples"]:
            prompt += f"""
Similar comment: "{ex.comment_text}"
Correct category: {ex.category} (confidence: {ex.confidence})
Reasoning: {ex.reasoning}
"""
    
    # 注入用户纠正记录（关键！）
    if rag_context["corrections"]:
        prompt += "\n\n## ⚠️ Previous Correction Cases (IMPORTANT):\n"
        prompt += "The following are cases where the AI was previously wrong. "
        prompt += "Learn from these mistakes:\n"
        for cor in rag_context["corrections"]:
            prompt += f"""
Comment: "{cor.comment_text}"
AI incorrectly classified as: {cor.ai_category}
Correct classification: {cor.correct_category}
Why AI was wrong: {cor.user_note or cor.error_type}
"""
    
    # 注入频道风格偏好
    if rag_context["channel_style"]:
        style = rag_context["channel_style"]
        prompt += f"\n\n## Channel Preferences:\n"
        prompt += f"- Tone: {style.tone}\n"
        prompt += f"- Sensitivity: {style.sensitivity_level}\n"
        if style.custom_rules:
            prompt += f"- Custom rules: {', '.join(style.custom_rules)}\n"
    
    # 注入用户行为画像
    if rag_context["user_profile"]:
        user = rag_context["user_profile"]
        prompt += f"\n\n## Commenter Context:\n"
        prompt += f"- Behavior pattern: {user.behavior_tag}\n"
        prompt += f"- Total comments: {user.total_comments}\n"
        prompt += f"- Risk score: {user.risk_score}/100\n"
        if user.is_blacklisted:
            prompt += "- ⚠️ THIS USER IS BLACKLISTED\n"
    
    # 最后注入要分类的新评论
    prompt += f"\n\n## Comment to Classify:\n\"{new_comment}\""
    
    return prompt
```

---

## 🎯 RAG 的作用范围 (Scope)

### RAG 可以做什么 ✅

| 功能 | 说明 | 效果 |
|------|------|------|
| **相似案例参考** | 找到类似的历史评论作为分类参考 | 提高准确率 10-20% |
| **错误修正记忆** | 记住之前的分类错误，避免重复 | 减少重复错误 70%+ |
| **频道个性化** | 根据不同创作者的偏好调整分类 | 提高用户满意度 |
| **用户画像追踪** | 了解评论者的历史行为模式 | 辅助判断意图 |
| **多语言支持** | 通过案例库覆盖更多语言 | 扩展语言支持 |
| **动态学习** | 持续从新数据中学习 | 持续改进 |

### RAG 不能做什么 ❌

| 限制 | 原因 | 替代方案 |
|------|------|---------|
| **理解视频上下文** | RAG 只有文本评论，没有视频内容 | 创作者提供视频摘要 |
| **实时事件理解** | 知识库更新有延迟 | 定期更新 + 降低 confidence |
| **深度讽刺检测** | 讽刺高度依赖文化和个人理解 | 标记为人工审核 |
| **替代 Prompt 工程** | RAG 是 Prompt 的补充，不是替代 | 两者协同工作 |

### RAG vs Prompt vs 模型微调 的分工

```
┌─────────────────────────────────────────────────────────┐
│                    完整 AI 系统                          │
│                                                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │    Prompt     │  │     RAG      │  │    Model     │  │
│  │  (做什么)     │  │  (活动范围)   │  │   (谁来做)    │  │
│  │              │  │              │  │              │  │
│  │ • 分类规则    │  │ • 历史案例    │  │ • 语义理解    │  │
│  │ • 输出格式    │  │ • 纠正记录    │  │ • 推理能力    │  │
│  │ • Few-shot   │  │ • 频道偏好    │  │ • 生成能力    │  │
│  │ • Guidelines │  │ • 用户画像    │  │ • 多语言支持  │  │
│  │              │  │              │  │              │  │
│  │ 固定规则层    │  │ 动态知识层    │  │ 基础能力层    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                                                         │
│  Prompt 定义: AI 必须做什么、输出什么格式                   │
│  RAG 提供: AI 可以参考什么历史数据                         │
│  Model 决定: AI 有多好的理解和生成能力                      │
└─────────────────────────────────────────────────────────┘
```

---

## 🛠️ 技术选型建议

### 向量数据库

| 选项 | 优点 | 缺点 | 推荐场景 |
|------|------|------|---------|
| **Pinecone** | 全托管, 易用, 扩展好 | 收费较贵 | 生产环境, 企业级 |
| **Weaviate** | 开源, 功能丰富 | 部署复杂 | 需要自定义的团队 |
| **ChromaDB** | 轻量, 本地开发友好 | 不适合大规模 | MVP / 原型 |
| **Supabase pgvector** | 集成 PostgreSQL | 性能一般 | 已用 Supabase 的项目 |
| **Qdrant** | 高性能, 开源 | 社区较小 | 性能敏感的场景 |

**推荐 MVP**: ChromaDB (本地) → 生产迁移到 Pinecone 或 Qdrant

### Embedding 模型

| 模型 | 维度 | 价格 | 推荐 |
|------|------|------|------|
| `text-embedding-3-small` (OpenAI) | 1536 | $0.02/1M tokens | MVP 首选 |
| `text-embedding-3-large` (OpenAI) | 3072 | $0.13/1M tokens | 高精度需求 |
| `voyage-3` (Voyage AI) | 1024 | $0.06/1M tokens | 多语言优秀 |
| `all-MiniLM-L6-v2` (HuggingFace) | 384 | 免费 | 本地部署/预算有限 |

**推荐 MVP**: `text-embedding-3-small` (性价比最高)

---

## 📊 RAG 性能指标

| 指标 | 定义 | 目标 |
|------|------|------|
| **检索准确率** | 检索到的案例与新评论相关的比例 | > 80% |
| **检索延迟** | 从评论输入到 RAG 结果返回 | < 200ms |
| **知识库覆盖率** | 新评论能找到相似案例的比例 | > 60% |
| **纠正命中率** | 之前纠正过的错误不再重复的比例 | > 90% |
| **上下文窗口利用率** | RAG 注入的 token 数 / 总 token 限制 | < 30% |

---

## 🚀 实施路线图

### Phase 1: MVP (Week 1-2)
```
- 使用 ChromaDB 本地部署
- 导入 100 条标注数据
- 实现基础相似案例检索 (top-3)
- Prompt 不变，仅添加 RAG context 注入
- 测试: 检索准确率是否 > 70%
```

### Phase 2: 反馈闭环 (Week 3-4)
```
- 添加反馈纠正库
- 实现用户纠正 → 向量化 → 存储 流程
- 在检索中加入纠正案例优先
- 测试: 重复错误率是否下降 50%+
```

### Phase 3: 个性化 (Month 2)
```
- 添加频道风格库
- 添加用户行为库
- 实现频道级个性化分类
- 测试: 用户满意度是否提升 10%+
```

### Phase 4: 生产级 (Month 3+)
```
- 迁移到 Pinecone/Qdrant
- 优化检索性能 (< 100ms)
- 添加 A/B 测试框架
- 实现自动知识库更新
- 监控 + 告警
```

