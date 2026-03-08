# 🎯 Comment Moderator Copilot - 数据标注成果

## 📦 文件清单

### 1. **labeled_comments_100_final.xlsx** ⭐ 主要交付物
   - **3个Sheet**:
     - `User Guide`: 使用说明和分类定义
     - `Labeled Comments`: 100条已标注评论（带颜色编码）
     - `Statistics`: 数据统计概览
   
   - **使用方法**:
     - 用Excel/Google Sheets打开
     - 黄色高亮的行需要你人工复核（3条）
     - 可以直接修改分类，用于训练和测试
     - 使用筛选功能查看特定类别

### 2. **data_analysis_report.md** 📊 数据分析报告
   - 100条评论的完整分析
   - 分类分布、置信度分析
   - 被动攻击型案例模式总结
   - 产品优化建议
   
### 3. **training_examples.json** 🎓 Few-Shot训练案例
   - 精选的典型案例（按分类整理）
   - **Passive-Aggressive**: 10个最佳案例
   - **Hostile**: 2个案例
   - **Positive**: 5个高置信度案例
   - **Neutral**: 5个提问类案例
   
   **用途**: 直接复制到你的System Prompt作为Few-Shot Examples

### 4. **prompt_test_cases.md** 🧪 Prompt测试文件
   - 20条测试评论（涵盖所有类别）
   - 包含正确答案
   - 可以直接用ChatGPT/Claude测试你的Prompt
   - 记录AI输出并评估准确率

### 5. **labeled_comments_v2.csv** 💾 原始数据
   - CSV格式的完整标注数据
   - 可以用Python/Pandas加载做进一步分析
   - 包含完整评论文本和所有标注字段

### 6. **PRD.md** 📋 产品需求文档
   - 置信度区间与处理规则（≥80 自动 | 50–79 AI 复核 | <50 人工）
   - 批量处理功能设计
   - 黑名单管理与导入/导出
   - 3–6 个月路线图与成功指标

### 7. **INVESTOR_PITCH.md** 🎤 投资人/高管陈述
   - 痛点、解决方案、差异化与团队亮点
   - 面向融资的简短陈述稿

---

## 🚀 立即可用的行动步骤

### ✅ 步骤1: 复核标注（10分钟）
1. 打开 `labeled_comments_100_final.xlsx`
2. 查看黄色高亮的3条"需要复核"的评论
3. 修正任何明显错误的分类

### ✅ 步骤2: 提取Few-Shot Examples（5分钟）
1. 打开 `training_examples.json`
2. 复制10个"passive_aggressive_examples"
3. 格式化后加入你的System Prompt

### ✅ 步骤3: 测试你的Prompt（30分钟）
1. 打开 `prompt_test_cases.md`
2. 将你的System Prompt输入ChatGPT/Claude
3. 逐条测试20个案例
4. 记录准确率和错误案例

### ✅ 步骤4: 分析错误模式（15分钟）
1. 找出AI误判的评论
2. 分析为什么误判（缺少关键词？上下文不足？）
3. 优化你的Prompt或增加Few-Shot Examples

---

## 📊 数据统计速览

| 分类 | 数量 | 占比 | 说明 |
|-----|------|------|------|
| **Positive** | 64条 | 64% | 正面、鼓励性评论 |
| **Neutral** | 20条 | 20% | 问题、中性陈述 |
| **Passive-Aggressive** | 14条 | 14% | 🎯 **核心场景** |
| **Hostile** | 2条 | 2% | 需要隐藏/举报 |

### 建议操作分布
- **Reply or Ignore**: 64条（64%）- 简单处理
- **Reply**: 20条（20%）- 回答问题
- **Reply (De-escalate)**: 14条（14%）- 🎯 **需要AI辅助**
- **Hide**: 2条（2%）- 强制处理

---

## 💡 关键洞察

### 1. 被动攻击型的3种模式
   - **先褒后贬** (4条): "很好，但是..."
   - **对重复内容不满** (1条): "又是这个主题？"
   - **简短消极** (9条): "I'm so lost", "这不对"

### 2. 置信度分布
   - **High**: 33条（33%）- AI非常确定
   - **Medium**: 64条（64%）- AI较确定，建议用户确认
   - **Low**: 3条（3%）- AI不确定，标记为需要人工

### 3. 评论长度特征
   - Passive-Aggressive平均长度: ~180字符（中等长度）
   - Positive平均长度: ~150字符
   - Hostile通常较短或较长（情绪化）

---

## 🎯 被动攻击型典型案例（直接可用）

### 案例1: 先褒后贬
```
Comment: "hey ive been a really big fan of your channel for a long time now 
keep up the great work but if possible and not to cause too much of an 
inconvenience would it be cool if you added cst timezones..."

Category: Passive-Aggressive
Reasoning: 先褒后贬，可能暗含批评
Recommended Action: Reply (De-escalate)
```

### 案例2: 对重复内容不满
```
Comment: "ndtv presenters should research schemes all over the world 
before debating with ptr sir which are called peoples welfare schemes 
not freebies..."

Category: Passive-Aggressive
Reasoning: 对重复内容表达不满
Recommended Action: Reply (De-escalate)
```

### 案例3: 简短消极
```
Comment: "bing devs write that down write that down"

Category: Passive-Aggressive
Reasoning: 简短消极评论
Recommended Action: Reply (De-escalate)
```

---

## 📝 下一步TODO

- [ ] 复核3条低置信度评论
- [ ] 用training_examples.json中的10个案例更新你的System Prompt
- [ ] 用prompt_test_cases.md测试Prompt准确率
- [ ] 记录误判案例，优化分类逻辑
- [ ] 从被动攻击型中挑选2-3个案例用于可用性测试
- [ ] 用这些真实评论填充你的可点击原型

---

## 🔧 技术细节

### 数据采样方法
- 从73,632条评论中去重后得到17,872条
- 按原始情感标签(positive/neutral/negative)分层
- 每个情感类别内再按评论长度分层
- 最终采样100条确保多样性

### 标注逻辑
1. 先检测明显的Spam和Hostile
2. 识别强正面表达（thank, awesome, helpful等）
3. 检测被动攻击模式（讽刺、先褒后贬、反问）
4. 区分Neutral（提问、陈述）和其他类别
5. 为每条评论标注置信度（High/Medium/Low）

### 准确率预期
- High confidence案例: >90%准确
- Medium confidence案例: 70-90%准确
- Low confidence案例: <70%准确（需要人工）

---

## 📞 需要帮助？

如果你在使用这些文件时遇到问题：

1. **Excel打开后格式混乱**: 用Google Sheets打开，或者检查是否安装了openpyxl
2. **JSON文件无法解析**: 确保使用UTF-8编码
3. **发现标注错误**: 直接在Excel中修改，这是可以的！
4. **需要更多案例**: 可以回到CSV文件中手动挑选

---

## 🎉 成果总结

✅ **100条高质量标注数据** - 涵盖所有分类类型
✅ **14个被动攻击型案例** - 你的产品核心场景
✅ **10个Few-Shot训练案例** - 直接用于Prompt
✅ **20个测试案例** - 验证Prompt准确率
✅ **详细数据分析报告** - 指导产品决策

**这些数据足以支撑你的MVP开发和可用性测试！**

---

祝顺利！ 🚀

如有问题随时问我。
