# Part 2: Responsible AI Charter — Comment Moderator Copilot

> **Product**: Comment Moderator Copilot | **Date**: 2026-02-19  
> **Purpose**: This document records concrete commitments in development and operations, not vague aspirations.

---

## 1. Principles

**What values guide your development? (Be specific, not generic)**

| Principle | Concrete Meaning | Product Manifestation |
|-----------|------------------|----------------------|
| **Human-in-the-loop** | High-impact decisions require human confirmation | Confidence <80 must go to human review; blacklist suggestions never auto-execute; auto-replies editable before publish |
| **Minimize harm to commenters** | Avoid unfairly silencing legitimate expression | Cap confidence for PA/Neutral edge cases to reduce misclassification as Hostile; provide "why hidden" explanation template |
| **Transparency to creators** | Creators should understand AI decision basis | Show confidence, classification rationale, and alternative categories per comment; periodic error-pattern feedback |
| **Data minimization** | Collect and store only what is necessary | Do not store sensitive fields beyond comment text; blacklist retains only username, reason, timestamp |
| **Continuous improvement** | Learn from errors | User corrections written to feedback_log, drive Prompt/RAG updates; periodic bias and accuracy audits |

---

## 2. Guardrails

**What specific safeguards will you implement?**

| Category | Measure | Implementation |
|-----------|---------|----------------|
| **Classification Boundary** | PA never auto-processed | Even when confidence ≥80, Passive-Aggressive does not trigger auto-reply; routed to human queue |
| **Confidence Calibration** | Cap confidence for mixed-signal cases | In prompts: mixed signals → cap confidence at 70; non-English → reduce by 15–25 points |
| **Blacklist** | Suggestions never auto-execute | risk_score ≥80 only shown in "Suggest to Add" list; creator must confirm before adding |
| **Bulk Actions** | Prevent accidental execution | Confirmation modal before batch approve/decline/blacklist; support undo for last bulk action |
| **Data Access** | Least privilege | Only authorized roles can export blacklist; operation logs recorded |
| **Output Filtering** | Reply content safety | Reply-generation prompt prohibits offensive or discriminatory language; optional content-safety layer |

---

## 3. Monitoring

**How will you detect problems after launch?**

| Metric | Monitoring Method | Alert Threshold |
|--------|-------------------|-----------------|
| **False Negative Rate (Hostile)** | Manual sampling + user report review | >3% triggers review |
| **User Correction Rate** | feedback_log statistics | >15% triggers Prompt optimization |
| **High-Confidence Error Rate** | Share of confidence ≥90 corrected by users | >3% treated as serious, prioritized fix |
| **Auto-Process Undo Rate** | Count of users undoing auto-reply/hide | Unusual spike triggers investigation |
| **Accuracy by Language/Region** | Stratified sampling | Expand few-shot when non-English significantly below English |
| **Blacklist Mis-Add Appeals** | If appeal channel exists, track mis-add rate | Set threshold after baseline established |

---

## 4. Response Plan

**What will you do if you discover a serious issue?**

| Phase | Action |
|-------|--------|
| **Discovery** | Detect serious issue via monitoring, user feedback, or internal testing (e.g., mass misclassification, data breach, security vulnerability) |
| **Assessment** | Within 24h, assess scope: affected user count, data types, reversibility |
| **Containment** | Immediate containment: disable affected auto-processing, rollback model/config, pause affected features |
| **Communication** | Notify affected creators (if identifiable); report to platform and regulators as required |
| **Remediation** | Root-cause analysis; fix, test, and gradual rollout before full re-enable |
| **Retrospective** | Update Risk Assessment and Charter; strengthen monitoring and guardrails |

---

## 5. Governance

**Who reviews and approves AI decisions?**

| Role | Responsibility |
|------|----------------|
| **Product Lead** | Approve confidence thresholds, auto-process rules, blacklist logic changes |
| **Technical Lead** | Approve model updates, Prompt changes, data pipeline modifications |
| **Compliance/Legal** (if applicable) | Review privacy policy, ToS, data retention, and cross-border compliance |
| **Periodic Review** | Quarterly review of Risk Assessment, monitoring metrics, response plan drill |

**Decision Principle**: Changes to auto-process rules, blacklist logic, or data use require Product + Technical sign-off; serious incidents escalate to leadership.

---

## 6. Tensions Acknowledged

We acknowledge real tensions between "moving fast" and "being responsible":

- **Tension**: Increasing auto-process share would significantly reduce creator workload but would expand the impact of misclassification.
- **Choice**: We choose a conservative threshold (≥80 for auto) to prioritize reducing harm to commenters.
- **Tension**: Improving multilingual and edge-case coverage would delay launch.
- **Choice**: MVP focuses on English first; clearly label lower confidence for non-English; plan multilingual support in roadmap.

---

*Responsible AI Charter v1.0 — 2026-02-19*
