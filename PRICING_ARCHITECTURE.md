# Comment Moderator Copilot — Full Pricing Architecture

> **Model**: Claude 3.5 Sonnet only | **Scope**: Cost per inference, task, user/month + Revenue per user

---

## 1. Claude 3.5 Sonnet Pricing (Reference)

| Type | Price (per 1M tokens) |
|------|------------------------|
| **Input** | $3.00 |
| **Output** | $15.00 |

---

## 2. Cost per Inference

**Definition**: One LLM API call (single request/response).

| Inference Type | Input Tokens | Output Tokens | Cost per Inference |
|----------------|--------------|---------------|---------------------|
| **Classification** | 1,500 | 150 | **$0.00675** |
| **Reply Generation** | 350 | 80 | **$0.00165** |
| **RAG Embedding** (OpenAI) | 50 | — | $0.000001 |

**Calculation (Classification)**:
```
Input:  1,500 × ($3 / 1,000,000)  = $0.0045
Output:   150 × ($15 / 1,000,000) = $0.00225
────────────────────────────────────────────
Total:                            = $0.00675
```

**Calculation (Reply Generation)**:
```
Input:   350 × ($3 / 1,000,000)  = $0.00105
Output:   80 × ($15 / 1,000,000) = $0.00120
────────────────────────────────────────────
Total:                           = $0.00225
```

---

## 3. Cost per Task

**Definition**: Full processing of **one comment** (classification + optional reply).

| Task Type | Inferences | Cost per Task |
|-----------|------------|---------------|
| **Classification only** | 1 (classification) | **$0.00675** |
| **Classification + Auto-reply** | 1 classification + 1 reply | **$0.00900** |

**Assumptions**:
- 100% of comments → classification (1 inference)
- 25% of comments → auto-reply (Positive/Neutral, confidence ≥80)
- **Blended cost per task** = $0.00675 + (0.25 × $0.00225) = **$0.00731**

| Scenario | Classification % | Reply % | Cost per Task |
|----------|------------------|---------|---------------|
| Classification only | 100% | 0% | $0.00675 |
| Low reply rate | 100% | 15% | $0.00709 |
| **Blended (default)** | 100% | 25% | **$0.00731** |
| High reply rate | 100% | 40% | $0.00765 |

---

## 4. Cost per User per Month

**Definition**: Total AI cost for one creator (one YouTube channel) per month.

| User Tier | Comments/Month | Tasks/Month | Cost per User/Month |
|-----------|----------------|-------------|---------------------|
| **Starter** | 200 | 200 | **$1.46** |
| **Growth** | 500 | 500 | **$3.66** |
| **Pro** | 2,000 | 2,000 | **$14.62** |
| **Business** | 5,000 | 5,000 | **$36.55** |
| **Enterprise** | 10,000 | 10,000 | **$73.10** |

**Calculation (Pro tier, 2,000 comments)**:
```
Tasks:     2,000 comments
Blended:   $0.00731 per task
────────────────────────────────
Total:     2,000 × $0.00731 = $14.62/month
```

**Cost breakdown by inference type (Pro tier)**:
| Component | Inferences | Unit Cost | Subtotal |
|-----------|------------|-----------|----------|
| Classification | 2,000 | $0.00675 | $13.50 |
| Reply generation | 500 (25%) | $0.00225 | $1.13 |
| **Total** | | | **$14.63** |

---

## 5. Revenue per User

**Pricing model**: Subscription tiers (SaaS for creators).

| Tier | Comments Included | Price/Month | Revenue per User |
|------|-------------------|-------------|------------------|
| **Free** | 100 | $0 | $0 |
| **Starter** | 300 | $4.99 | $4.99 |
| **Growth** | 750 | $9.99 | $9.99 |
| **Pro** | 3,000 | $19.99 | $19.99 |
| **Business** | 8,000 | $39.99 | $39.99 |
| **Enterprise** | 20,000 | $79.99 | $79.99 |

---

## 6. Full Pricing Architecture Summary

| User Tier | Comments/Mo | Cost/User/Mo | Revenue/User/Mo | Gross Margin |
|-----------|-------------|--------------|-----------------|--------------|
| Free | 100 | $0.73 | $0 | — |
| **Starter** | 300 | $2.19 | $4.99 | **56%** |
| **Growth** | 750 | $5.48 | $9.99 | **45%** |
| **Pro** | 3,000 | $21.93 | $19.99 | **-10%*** |
| **Business** | 8,000 | $58.48 | $39.99 | **-46%*** |
| **Enterprise** | 20,000 | $146.20 | $79.99 | **-83%*** |

\* High tiers may need usage overage or higher pricing to achieve positive margin.

**Revised pricing for profitability (Pro+)**:
| Tier | Price | Cost | Margin |
|------|-------|------|--------|
| Pro | $29.99 | $21.93 | 27% |
| Business | $59.99 | $58.48 | 3% |
| Enterprise | $149.99 | $146.20 | 3% |

---

## 7. Unit Economics (Blended)

**Blended cost per task**: $0.00731  
**Blended revenue per task** (at $19.99 for 3,000 comments): $0.00666  
→ **Need higher price or lower usage** for Pro tier to be profitable.

**Break-even price** (Pro, 3,000 comments):
```
Cost: $21.93
Break-even: $21.93 / 0.70 (target 30% margin) = $31.33/month
```

---

## 8. Visual Summary

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  PRICING ARCHITECTURE — Claude 3.5 Sonnet                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  1. COST PER INFERENCE                                                      │
│     Classification:  $0.00675  |  Reply:  $0.00225                          │
│                                                                             │
│  2. COST PER TASK (1 comment, 25% reply rate)                               │
│     $0.00731                                                                 │
│                                                                             │
│  3. COST PER USER PER MONTH                                                  │
│     Starter (300):   $2.19   |  Growth (750):   $5.48                        │
│     Pro (3,000):     $21.93  |  Business (8K):  $58.48                       │
│                                                                             │
│  4. REVENUE PER USER PER MONTH                                              │
│     Starter:  $4.99  |  Growth:  $9.99  |  Pro:  $29.99                      │
│     Business: $59.99 |  Enterprise: $149.99                                  │
│                                                                             │
│  5. MARGIN (Cost vs Revenue)                                                │
│     Starter:  ~56%  |  Growth:  ~45%  |  Pro:  ~27%                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

*Pricing Architecture v1.0 — Claude 3.5 Sonnet — 2026-03*
