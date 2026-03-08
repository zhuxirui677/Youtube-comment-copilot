# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()
for s in doc.sections:
    s.top_margin = Inches(0.5)
    s.bottom_margin = Inches(0.5)
    s.left_margin = Inches(0.6)
    s.right_margin = Inches(0.6)

style = doc.styles['Normal']
style.font.size = Pt(9)
style.font.name = 'Calibri'  # Fallback for compatibility

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('朱曦瑞')
run.bold = True
run.font.size = Pt(12)
p = doc.add_paragraph('13328785031  |  zhuxirui677@gmail.com  |  英语流利')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)

h = doc.add_paragraph('教育背景')
h.runs[0].bold = True
h.runs[0].font.size = Pt(10)
h.paragraph_format.space_after = Pt(2)
p = doc.add_paragraph()
p.add_run('华盛顿大学 (QS #81)').bold = True
p.add_run('  美国 | 2025.9 – 2027.3  |  技术创新与机器人方向 硕士')
p.paragraph_format.space_after = Pt(0)
p = doc.add_paragraph()
p.add_run('厦门大学 (985/211)').bold = True
p.add_run('  厦门 | 2021.9 – 2025.6  |  艺术教育 学士（辅修：用户研究与设计）')
p.paragraph_format.space_after = Pt(4)

h = doc.add_paragraph('实习经历')
h.runs[0].bold = True
h.runs[0].font.size = Pt(10)
h.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('厦门晨起时代网络科技 — 产品运营实习生').bold = True
p.add_run('  厦门 | 2025.6–8')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• 跨境运营：与 TikTok 官方合作，从 0 到 1 帮助中国商家入驻 TikTok Shop；通过竞品研究与受众画像支持英国市场拓展，设计本地化账号定位与品类策略，缩短冷启动周期。', style='List Bullet')
doc.add_paragraph('• 内容与数据：负责短视频全流程（脚本→剪辑→投放）；2 个月内上线 20 支高转化视频（单支 400+ 销量，店铺 4.7/5 评分）；追踪 CTR/CVR/ROI，A/B 测试素材迭代。', style='List Bullet')
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('厦门青叶智能科技 — AI 产品经理实习生').bold = True
p.add_run('  厦门 | 2025.3–6')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• 产品规划：参与腾讯联合技术 workshop，产出 5 份 AI 视觉产品规划（痛点、竞品拆解、API 可行性）；5 个 Figma/Mockingbird 原型及用户流程图。', style='List Bullet')
doc.add_paragraph('• 场景落地：农业视觉质检 AI 应用层设计；标注规则、数据看板（异常告警+复检流程），降低用户使用门槛。', style='List Bullet')
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('珠海康百世网络科技 — 产品经理实习生').bold = True
p.add_run('  厦门 | 2024.7–2025.1')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• 产品设计：主导 O2O 外卖平台开发，C 端（浏览/购物车/结算）与 B 端（商家入驻/菜单/配送）流程；PRD 撰写，可用性测试（走查+深度访谈）。', style='List Bullet')
doc.add_paragraph('• 运营支持：3D 素材（Figma/Blender）、活动物料；冷启动获客（首单优惠、推荐有礼）。', style='List Bullet')
p.paragraph_format.space_after = Pt(4)

h = doc.add_paragraph('项目经历')
h.runs[0].bold = True
h.runs[0].font.size = Pt(10)
h.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('LegalAgentBench-A2A — 法律 LLM 智能体评估系统（核心开发）').bold = True
p.add_run('  2025–2026')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• 架构：300 法律任务→JSON 配置，37 领域工具，think-act-observe 日志追踪。算法：Hybrid-RAG + CoT + Self-RAG；知识图谱审计机制。交付：Docker→GHCR，AgentBeats 平台，DuckDB 排行榜。', style='List Bullet')
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('Med Gamma — 医疗 AI 模型量化与边缘部署').bold = True
p.add_run('  2025')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• PTQ + QAT：FP32→INT8/INT4，4× 内存压缩，3–5× 推理加速；对照临床阈值验证准确率保留。', style='List Bullet')
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('Comment Moderator Copilot — AI 评论审核仪表盘').bold = True
p.add_run('  2026')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• PRD + 四模块仪表盘；置信度分流（≥80 自动，<80 人工）、批量处理、黑名单风险评分。分类 pipeline + 反馈闭环；Responsible AI 约束；指标（准确率≥85%，漏判<3%）。', style='List Bullet')
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
p.add_run('Oops! tap it again! — 节奏游戏 | 数学建模竞赛').bold = True
p.add_run('  2026 | 2024')
p.paragraph_format.space_after = Pt(1)
doc.add_paragraph('• 节奏游戏：Python + librosa 节拍检测→可玩谱面；音符同步、三轨道平衡。建模：回归、时间序列、线性规划；Python（Pandas, Matplotlib）数据分析。', style='List Bullet')
p.paragraph_format.space_after = Pt(4)

h = doc.add_paragraph('技能')
h.runs[0].bold = True
h.runs[0].font.size = Pt(10)
h.paragraph_format.space_after = Pt(1)
doc.add_paragraph('产品：PRD、用户旅程、JTBD、竞品分析、A/B 测试、敏捷  |  研究：访谈、问卷、可用性测试  |  设计：Figma、Mockingbird、Axure、Unity、Blender  |  技术：Python、SQL、HTML/CSS、GitHub、AI Prompting、Docker  |  数据：Excel、回归、时间序列、ROI/CTR/CVR 监控')

doc.save('/Users/zhuxirui/Desktop/copilot/RESUME_朱曦瑞_中文.docx')
print('RESUME_朱曦瑞_中文.docx saved')
