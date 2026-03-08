# 测试流程文档: Comment Moderator Copilot

> 完整的 End-to-End 测试方案：从 Prompt 测试到生产验证

---

## 📐 测试层级总览

```
┌─────────────────────────────────────────────────────────┐
│                    测试金字塔                             │
│                                                         │
│                    ╱ ╲                                   │
│                   ╱ E2E╲            ← 端到端测试         │
│                  ╱(5条) ╲           ← 完整流程验证       │
│                 ╱─────────╲                              │
│                ╱ Integration╲       ← 集成测试           │
│               ╱  (20条)     ╲      ← 组件间协作         │
│              ╱───────────────╲                           │
│             ╱   Component     ╲    ← 组件测试           │
│            ╱    (50条)         ╲   ← 分类/回复/RAG 单独  │
│           ╱─────────────────────╲                        │
│          ╱      Unit Tests       ╲ ← 单元测试           │
│         ╱       (100条)           ╲← Prompt 基础功能    │
│        ╱───────────────────────────╲                     │
└─────────────────────────────────────────────────────────┘
```

---

## 🧪 Phase 1: 单元测试 (Unit Tests)

### 1.1 分类 Prompt 基础测试

**目的**: 验证 Prompt 能正确分类明确的评论

**测试集**: 100 条评论 (来自 `labeled_comments_100_final.xlsx`)

**测试步骤**:

```
Step 1: 准备
  - 加载 System Prompt (V2.0) 到 ChatGPT/Claude
  - 准备 100 条评论测试集
  
Step 2: 执行
  - 逐条输入评论
  - 记录 AI 输出 (category, confidence_score, reasoning, action)
  
Step 3: 评估
  - 对比 AI 输出 vs 标注结果
  - 计算各项指标
  
Step 4: 记录
  - 填写测试评分表
  - 标记所有错误案例
```

**通过标准**:

| 指标 | 最低要求 | 优秀 |
|------|---------|------|
| 总体分类准确率 | ≥ 80% | ≥ 90% |
| Positive 准确率 | ≥ 85% | ≥ 95% |
| Neutral 准确率 | ≥ 80% | ≥ 90% |
| PA 准确率 | ≥ 70% | ≥ 85% |
| Hostile 准确率 | ≥ 90% | ≥ 98% |
| Spam 准确率 | ≥ 95% | ≥ 99% |
| False Negative (Hostile) | < 5% | < 2% |
| JSON 格式正确率 | ≥ 95% | 100% |

### 1.2 Confidence Score 校准测试

**目的**: 验证 confidence score 与实际准确率的一致性

**步骤**:

```
1. 将所有测试结果按 confidence_score 分组:
   - Group A: 90-100
   - Group B: 70-89
   - Group C: 50-69
   - Group D: 0-49

2. 计算每组的实际准确率:
   - Group A 实际准确率应 > 95%
   - Group B 实际准确率应 > 80%
   - Group C 实际准确率应 > 60%
   - Group D 实际准确率应 > 40%

3. 评估校准质量:
   - 如果实际准确率 ≈ 预期准确率 → 校准良好
   - 如果实际远高于预期 → AI 过于保守
   - 如果实际远低于预期 → AI 过于自信
```

**通过标准**: 各组实际准确率与预期偏差 < 15%

### 1.3 回复生成质量测试

**目的**: 验证 AI 生成的回复质量

**测试集**: 20 条需要回复的评论 (5 PA + 5 Positive + 5 Neutral + 5 Hostile)

**评估清单 (每条回复)**:

```
☐ 字数 < 60
☐ 没有使用 "Actually", "If you had...", "Sorry but..."
☐ 承认了用户的关注点
☐ 语气友好专业
☐ 以积极语气结尾
☐ 使用了不超过 1 个 emoji
☐ 正确选择了回复策略
☐ 符合 Tier 分层 (根据 confidence)
☐ 不含虚假信息
☐ 不包含防御性语言
```

**评分**: 每条 10 分，总分 200

**通过标准**: ≥ 160/200 (80%)

### 1.4 用户行为标签测试

**目的**: 验证 user_behavior_tag 的准确性

**测试方法**:

```
准备 10 个虚拟用户画像:
- 2 个 loyal_fan (历史: 90%+ positive)
- 2 个 constructive_critic (有建设性建议)
- 2 个 troll (频繁 hostile/PA)
- 2 个 new_visitor (首次评论)
- 2 个 spammer (促销内容)

对每个用户的最新评论分类，检查 user_behavior_tag 是否正确
```

---

## 🧪 Phase 2: 组件测试 (Component Tests)

### 2.1 Batch Processing 测试

**目的**: 验证一键批量处理功能

**测试步骤**:

```
Step 1: 准备 50 条混合评论的批次
  - 25 条明确的 (应该被 auto-process)
  - 15 条中等的 (应该进入 ai_review)
  - 10 条模糊的 (应该进入 human_review)

Step 2: 执行 Batch Processing Prompt

Step 3: 验证:
  ☐ 返回了正确的 JSON 格式
  ☐ summary 中的 counts 正确
  ☐ auto_processed 的评论 confidence >= 90
  ☐ ai_review 的评论 confidence 在 70-89
  ☐ human_review 的评论 confidence < 70
  ☐ 每条评论都有 category, confidence, action
  ☐ Auto-reply 只出现在 Positive/Neutral
  ☐ Auto-hide 只出现在 Hostile
  ☐ Auto-report 只出现在 Spam
  ☐ PA 评论没有被 auto-process
```

**通过标准**: 所有 10 项验证全部通过

### 2.2 RAG 检索质量测试

**目的**: 验证 RAG 检索出的案例与新评论相关

**测试步骤**:

```
Step 1: 准备知识库
  - 导入 100 条标注数据到向量数据库
  - 导入 20 条反馈纠正案例

Step 2: 对 20 条新评论执行检索

Step 3: 人工评估:
  - 检索出的 top-3 案例是否相关？(1-5 分)
  - 检索出的纠正案例是否有帮助？(1-5 分)
  - 是否遗漏了明显相关的案例？

Step 4: 计算:
  - 平均相关性分数 (目标 ≥ 3.5/5)
  - 检索延迟 (目标 < 200ms)
  - 遗漏率 (目标 < 20%)
```

### 2.3 反馈闭环测试

**目的**: 验证用户纠正能被正确处理和学习

**测试步骤**:

```
Step 1: 模拟 10 条用户纠正
  - 5 条 FP_PA (误判为 PA，实际是 Positive/Neutral)
  - 3 条 FN_PA (漏判 PA，实际是 PA)
  - 2 条 POS_NEU_SWAP

Step 2: 检查数据记录
  ☐ feedback_log 正确存储了所有 10 条纠正
  ☐ error_type 被正确分类
  ☐ 向量化并存入 RAG 数据库

Step 3: 重新分类相同的 10 条评论 (带 RAG context)
  ☐ 之前的错误是否被纠正？(目标: ≥ 7/10)
  ☐ 是否引入了新的错误？(目标: 0)

Step 4: 检查 Prompt 更新建议
  ☐ 系统是否识别出 FP_PA 是高频错误？
  ☐ 系统是否建议添加新的 few-shot example？
```

---

## 🧪 Phase 3: 集成测试 (Integration Tests)

### 3.1 完整管道测试

**目的**: 验证从评论输入到处理完成的完整流程

```
评论输入 → 预处理 → RAG检索 → Prompt组装 → LLM推理 → 后处理 → 输出

测试 20 条评论的完整流程:

每条评论检查:
☐ 预处理正确 (清洗、语言检测)
☐ RAG 检索返回相关案例
☐ Prompt 正确组装 (System + RAG + Comment)
☐ LLM 返回有效 JSON
☐ Confidence score 在合理范围
☐ Action 与 category 一致
☐ 正确路由到对应处理队列
☐ 回复（如有）质量达标
```

### 3.2 模型降级测试

**目的**: 验证主模型不可用时的降级策略

```
Step 1: 模拟主模型 (Claude) API 不可用
Step 2: 系统应自动切换到备选模型 (GPT-4o-mini)
Step 3: 验证:
  ☐ 切换是否自动完成？
  ☐ 切换延迟 < 5s？
  ☐ 备选模型的分类结果是否可接受？
  ☐ 是否有告警通知？
  ☐ 主模型恢复后是否自动切回？
```

### 3.3 并发性能测试

**目的**: 验证系统在高负载下的表现

```
Step 1: 模拟 100 条评论同时到达
Step 2: 检查:
  ☐ 所有评论都被处理 (无遗漏)
  ☐ 处理延迟 P95 < 5s
  ☐ 没有 API rate limit 错误
  ☐ 队列管理正常
  ☐ 结果一致性 (相同评论应得到相同分类)
```

---

## 🧪 Phase 4: 端到端测试 (E2E Tests)

### 4.1 创作者工作流测试

**目的**: 模拟真实创作者的使用场景

**场景 1: 日常审核**

```
背景: 创作者早上登录，有 50 条新评论

操作流程:
1. 创作者点击 "一键处理"
   ☐ 系统分类所有 50 条评论
   ☐ 30 条 auto-processed (Positive/Neutral, score>=90)
   ☐ 12 条进入 AI review queue
   ☐ 8 条进入 human review queue
   ☐ Dashboard 显示正确的统计

2. 创作者审核 AI review queue
   ☐ 能看到 AI 的分类 + confidence + 回复建议
   ☐ 能一键批准 AI 建议
   ☐ 能修改分类/回复后确认
   ☐ 修改后的数据被记录到反馈系统

3. 创作者处理 human review queue
   ☐ 能看到 AI 的分析和不确定性说明
   ☐ 能选择分类并发送回复
   ☐ 处理后从队列中消失

4. 创作者检查 auto-processed 结果
   ☐ 能查看所有自动处理的评论
   ☐ 能撤销任何自动操作
   ☐ 撤销操作被记录

验证: 从50条到全部处理完毕 < 10分钟
```

**场景 2: 发现 troll**

```
背景: 某用户频繁发送 hostile 评论

操作流程:
1. 系统检测到用户 risk_score > 80
   ☐ Dashboard 发出告警
   ☐ 用户被标记为 "troll"

2. 创作者查看用户详情
   ☐ 能看到用户的完整评论历史
   ☐ 能看到 risk_score 和标签
   ☐ 能看到建议操作

3. 创作者将用户加入黑名单
   ☐ 用户后续评论自动隐藏
   ☐ 不消耗 AI 处理配额
   ☐ 黑名单列表更新

验证: 整个流程可在 2 分钟内完成
```

**场景 3: AI 分类投诉**

```
背景: 创作者认为 AI 的分类不对

操作流程:
1. 创作者在评论旁点击 "纠正分类"
   ☐ 弹出下拉菜单选择正确分类
   ☐ 可选: 添加备注说明原因
   ☐ 点击确认

2. 系统记录纠正
   ☐ 反馈日志更新
   ☐ 错误模式分析触发
   ☐ RAG 数据库更新

3. 下次类似评论出现
   ☐ RAG 检索到纠正案例
   ☐ 分类应该更准确
   ☐ 如仍不确定，confidence 应降低

验证: 纠正记录在 5s 内完成, 学习效果在下次生效
```

---

## 🧪 Phase 5: A/B 测试框架

### 5.1 Prompt 版本 A/B 测试

```
目的: 验证新版 Prompt 是否优于旧版

设计:
- Control (A): 当前 Prompt V2.0
- Treatment (B): 新版 Prompt V2.1 (添加了新 examples)
- 分流: 50% / 50%
- 持续时间: 2 周
- 样本量: 至少 500 条评论/组

关键指标:
- 分类准确率 (primary)
- 用户纠正率 (secondary)
- Confidence 校准 (secondary)

分析:
- 使用 chi-square test 检验准确率差异
- p-value < 0.05 → 统计显著
- 显著且 Treatment 优于 Control → 部署 V2.1
```

### 5.2 模型 A/B 测试

```
目的: 验证新模型是否优于当前模型

设计:
- Control (A): GPT-4o-mini
- Treatment (B): Claude 3.5 Sonnet
- 仅对 confidence < 90 的评论分流
- 持续时间: 1 周
- 样本量: 至少 200 条/组

决策标准:
- If PA 识别率提升 > 10% → 值得更高成本
- If 总体准确率提升 < 5% → 成本不值得
```

---

## 📋 测试执行清单

### 初次部署前 (Must Pass)

```
☐ Phase 1.1: 分类准确率 ≥ 80% (100条)
☐ Phase 1.2: Confidence 校准偏差 < 15%
☐ Phase 1.3: 回复质量 ≥ 80%
☐ Phase 2.1: Batch processing 全部验证通过
☐ Phase 4.1: 日常审核场景完整通过
```

### 每次 Prompt 更新后 (Regression)

```
☐ Phase 1.1: 重新测试 100 条，准确率不下降
☐ Phase 1.2: Confidence 校准不恶化
☐ Phase 2.3: 反馈闭环验证通过
☐ 所有之前修正的错误案例仍然正确
```

### 每月定期 (Monitoring)

```
☐ Phase 3.1: 完整管道测试 (20条)
☐ Phase 3.3: 并发性能测试
☐ Dashboard 指标审查:
  ☐ AI 准确率趋势
  ☐ 用户纠正率趋势
  ☐ Auto-process 撤销率
  ☐ 新增的错误模式
```

### 模型切换前 (Critical)

```
☐ Phase 1.1: 两个模型在相同测试集上对比
☐ Phase 3.2: 降级策略验证
☐ Phase 5.2: A/B 测试至少 1 周
☐ PA 识别率不下降 > 5%
☐ Hostile False Negative 不增加
```

---

## 📊 测试报告模板

```markdown
# 测试报告 - [日期] - [版本号]

## 测试概况
- 测试集: [X 条评论]
- 模型: [模型名称]
- Prompt 版本: [版本号]
- 测试人: [姓名]

## 结果摘要
| 指标 | 目标 | 实际 | 状态 |
|------|------|------|------|
| 总体准确率 | ≥80% | __% | ✅/❌ |
| PA 识别率 | ≥70% | __% | ✅/❌ |
| Hostile FN | <5% | __% | ✅/❌ |
| Confidence 校准 | <15% | __% | ✅/❌ |
| JSON 格式 | ≥95% | __% | ✅/❌ |

## 错误分析
[列出所有错误案例，分析原因]

## 改进建议
[基于错误分析的具体建议]

## 决策
☐ 通过 - 可以部署
☐ 条件通过 - 需要修复 X 个问题后再测
☐ 不通过 - 需要重大改进

## 下次测试计划
[具体的下一步行动]
```

---

## 🔧 测试工具和自动化

### 推荐工具链

| 工具 | 用途 | 阶段 |
|------|------|------|
| **Python + pytest** | 自动化测试脚本 | Phase 1-3 |
| **LangSmith** | LLM 调用追踪和评估 | Phase 1-4 |
| **Promptfoo** | Prompt A/B 测试 | Phase 5 |
| **Google Sheets** | 手动测试记录 | Phase 4 |
| **Grafana** | 监控仪表盘 | 生产监控 |

### 自动化测试脚本模板

```python
# test_classification.py (概念代码)

import json
from openai import OpenAI  # or anthropic

def test_classification(test_cases, system_prompt, model):
    results = []
    
    for case in test_cases:
        # 调用 LLM
        response = call_llm(
            system_prompt=system_prompt,
            user_message=f'Classify this comment: "{case["comment"]}"',
            model=model
        )
        
        # 解析 JSON 输出
        output = json.loads(response)
        
        # 对比
        result = {
            "comment_id": case["id"],
            "expected_category": case["category"],
            "actual_category": output["category"],
            "confidence_score": output["confidence_score"],
            "category_match": case["category"] == output["category"],
            "action_match": case["action"] == output["recommended_action"],
        }
        results.append(result)
    
    # 计算指标
    accuracy = sum(r["category_match"] for r in results) / len(results)
    
    return {
        "accuracy": accuracy,
        "results": results,
        "errors": [r for r in results if not r["category_match"]]
    }
```

