# Comment Moderator Copilot — Capability Mapping, Model Calls & Build vs Buy

> **Predictive | Generative | Agentic** + **Model calls per task** + **Build vs Buy**

---

## 1. Capability → Predictive / Generative / Agentic

| Capability | Type | Definition | Why |
|------------|------|------------|-----|
| **Comment Classification** | **Predictive** | Input: comment → Output: category, confidence, reasoning, action | Structured output into predefined classes (Positive/Neutral/PA/Hostile/Spam). No novel content generation. |
| **User Behavior Tagging** | **Predictive** | Input: comment + history → Output: behavior_tag (loyal_fan, troll, etc.) | Classification into predefined labels. Part of classification output. |
| **Embedding** (RAG) | **Predictive** | Input: text → Output: vector | Encode text to fixed-dimension vector. No generation. |
| **Reply Generation** | **Generative** | Input: comment + context → Output: new reply text | Creates novel text. Not selecting from predefined options. |
| **Pipeline Orchestration** | **Agentic (lightweight)** | Multi-step flow: preprocess → embed → retrieve → classify → route → (maybe) reply | Conditional routing, multi-step. Routing is **rule-based** (confidence threshold), not LLM-decided. No tool use, no ReAct. |
| **Feedback Loop** | **Agentic (lightweight)** | User corrects → write to RAG → (manual) prompt update | System learns from feedback. Human-in-the-loop; not fully autonomous. |

**Summary**:
- **Predictive**: Classification, Embedding, Behavior tagging
- **Generative**: Reply generation
- **Agentic**: Pipeline orchestration (rule-based routing), Feedback loop (human-in-loop)

**Note**: Not "full agentic" (no LLM-as-planner, no tool use, no autonomous goal pursuit). It's a **fixed pipeline** with conditional branching.

---

## 2. Model Calls per Task

**Task** = Full processing of **one comment** (classification + optional reply).

### 2.1 Without RAG

| Step | Capability | Model | Calls per Task |
|------|------------|-------|-----------------|
| 1 | Classification | Claude 3.5 Sonnet | **1** |
| 2 | Reply generation (25% of comments) | Claude 3.5 Sonnet | **0.25** (avg) |
| **Total** | | | **1.25 Claude calls** |

### 2.2 With RAG

| Step | Capability | Model | Calls per Task |
|------|------------|-------|-----------------|
| 1 | Embedding (new comment) | OpenAI text-embedding-3-small | **1** |
| 2 | Classification | Claude 3.5 Sonnet | **1** |
| 3 | Reply generation (25% of comments) | Claude 3.5 Sonnet | **0.25** (avg) |
| **Total** | | | **1 embedding + 1.25 Claude calls** |

### 2.3 Model Calls Summary

| Scenario | Embedding | Classification | Reply | **Total Model Calls** |
|----------|-----------|----------------|-------|------------------------|
| **MVP (no RAG)** | 0 | 1 | 0.25 | **1.25** |
| **With RAG** | 1 | 1 | 0.25 | **2.25** |

### 2.4 Per 1,000 Comments

| Scenario | Embedding | Classification | Reply | Total |
|----------|-----------|----------------|-------|-------|
| MVP | 0 | 1,000 | 250 | **1,250** |
| With RAG | 1,000 | 1,000 | 250 | **2,250** |

---

## 3. Build vs Buy

| Component | Build | Buy | Decision | Rationale |
|-----------|-------|-----|----------|-----------|
| **Comment Classification** | Custom prompt + few-shot on Claude | OpenAI Moderation API, Perspective API, Hive Moderation | **Build** | Our categories (PA, Hostile, Spam, etc.) and confidence scoring are custom. Off-the-shelf APIs don't match. |
| **Reply Generation** | Custom prompt on Claude | — | **Build** | No generic "reply to comment" API. Tone, brand voice are creator-specific. |
| **Embedding** | Train own model | OpenAI text-embedding-3-small | **Buy** | Embedding models are commoditized. OpenAI quality/cost is good. |
| **Vector DB** | Build on Postgres + pgvector | Pinecone, ChromaDB, Qdrant, Weaviate | **Buy** | Managed vector DB is faster to ship. |
| **RAG Pipeline** | Retrieval logic, context assembly | — | **Build** | Our schema (comment examples, corrections, channel style) is custom. |
| **Preprocessing** | Dedupe, language detect, cache | — | **Build** | Simple logic. No off-the-shelf fit. |
| **Dashboard / UI** | React, etc. | Lovable, Retool | **Build** (or low-code) | Product-specific UX. |
| **Feedback Loop** | feedback_log, prompt update workflow | — | **Build** | Core differentiator. |

### 3.1 Build vs Buy Summary

| Category | Build | Buy |
|----------|-------|-----|
| **AI / ML** | Classification, Reply gen, RAG logic | Embedding API, Vector DB |
| **Infra** | Preprocessing, orchestration | Vector DB, hosting |
| **Product** | Dashboard, feedback loop | — |

---

## 4. Visual Summary

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  CAPABILITY MAPPING                                                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  PREDICTIVE                    GENERATIVE                 AGENTIC               │
│  ──────────                    ──────────                 ───────               │
│  • Classification              • Reply generation         • Pipeline routing     │
│  • Embedding                   • (novel text)             • (rule-based)         │
│  • Behavior tagging                                           Feedback loop      │
│                                                                 (human-in-loop)   │
│                                                                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│  MODEL CALLS PER TASK (1 comment)                                                 │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  MVP (no RAG):     1.25 Claude calls                                             │
│  With RAG:         1 embedding + 1.25 Claude calls  =  2.25 total                │
│                                                                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│  BUILD vs BUY                                                                    │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                  │
│  BUILD:  Classification, Reply gen, RAG logic, Preprocessing, Dashboard,       │
│          Feedback loop                                                           │
│                                                                                  │
│  BUY:    Embedding (OpenAI), Vector DB (Pinecone/Chroma)                         │
│                                                                                  │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Alternative: Buy Classification (Trade-offs)

| Option | Pros | Cons |
|--------|------|------|
| **OpenAI Moderation API** | Cheap, fast | Binary (safe/unsafe). No PA, no confidence. |
| **Perspective API** | Free tier, toxicity score | Toxicity only. No PA, no custom categories. |
| **Hive Moderation** | Custom categories possible | Enterprise pricing, less flexible. |
| **Build (Claude + prompt)** | Full control, PA detection, confidence | Higher cost, prompt maintenance |

**Recommendation**: **Build** for classification. PA (passive-aggressive) detection is a differentiator; off-the-shelf APIs don't support it well.

---

*Capability Mapping v1.0 — 2026-03*
