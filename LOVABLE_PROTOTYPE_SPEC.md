# Lovable Prototype Specification: Comment Moderator Copilot

> **Usage**: Copy sections into Lovable. Start with "Quick Start Prompt" below, then add components one by one. All content is in English for Lovable.
>
> **Confidence Logic** (see PRD.md): ≥80 → Auto-Process (含自动回复) | <80 → Human Review

---

## Quick Start Prompt (Paste this first)

```
Build a responsive web app called "Comment Moderator Copilot" — a dashboard for YouTube creators to manage and moderate comments with AI assistance.

Design: Clean, professional, and developer-focused. Use a dark theme with soft blue accents, card-based layout, and generous padding. Font: Inter or similar sans-serif. Feel premium and data-driven.

Key pages:
1. Overview (home) — KPI cards, processing funnel, live comment stream
2. Comments — Filterable comment list with category badges
3. Users — User segments, blacklist management
4. AI Performance — Accuracy metrics and charts

Include a top navigation bar with: Overview | Comments | Users | AI Performance

Start with the Overview page and KPI cards. Use mock data for now.
Ask me any questions you need to fully understand what I want from this feature and how I envision it.
```

---

## Phase 1: Overview Page

### 1.1 Top Navigation Bar

```
Create a fixed top navigation bar with:
- App name/logo: "Comment Moderator Copilot" on the left
- Four nav links: Overview | Comments | Users | AI Performance
- Active state: highlight the current page with a subtle bottom border
- Right side: User avatar placeholder and a "Settings" icon button
- Style: Glassmorphism effect, semi-transparent background, subtle shadow
```

### 1.2 KPI Cards (4 cards in a row)

```
Create four KPI cards in a horizontal row. Each card has:
- A label (small, muted text)
- A large number (bold, prominent)
- A trend indicator (up/down arrow with percentage and "vs yesterday" or "vs last week")
- A subtle icon in the corner (optional)

Card 1: "Today's New Comments" — 147 — ↑12% vs yesterday
Card 2: "AI Processed" — 82% — ↑5% vs last week  
Card 3: "Needs Review" — 26 — ↓8% vs yesterday
Card 4: "User Satisfaction" — 87% — →0% vs last week

Style: Rounded corners (12px), soft shadow, hover lift effect, padding 24px
```

### 1.3 Processing Funnel

```
Create a vertical funnel visualization showing comment flow (NO AI Review Queue):

Total Comments (147)
  ├─ Auto-Processed (89, 61%) — green accent
  │   ├─ Auto-Replied: 72
  │   ├─ Auto-Hidden: 12
  │   └─ Auto-Reported: 5
  └─ Human Review Queue (58, 39%) — orange accent
      ├─ Processed: 32
      └─ Pending: 26

Do NOT show: AI Review Queue, Approved, Edited & Sent, Pending sub-states.
Use a stepped layout. Each tier is a card with a subtle left border color indicating status.
```

### 1.4 Live Comment Stream

```
Create a "Live Comment Stream" section showing the 10 most recent comments:

Each row displays:
- Timestamp (e.g., 14:32)
- Comment text (truncated to 80 chars with ellipsis)
- Category badge (color-coded: Positive=green, Neutral=gray, Passive-Aggressive=amber, Hostile=red, Spam=purple)
- Confidence score (e.g., 97)
- Action taken (e.g., "Auto-replied", "Auto-hidden", "需人工")
- Status indicator dot (green/yellow/red)

Example rows:
🟢 14:32 "Great video!" — Positive (97) — Auto-replied
🟠 14:31 "Could be shorter" — PA (72) — 需人工
🟢 14:30 "What mic?" — Neutral (95) — Auto-replied
🔴 14:28 "This sucks" — Hostile (91) — Auto-hidden

Style: Compact table or list, alternating row backgrounds for readability
```

### 1.5 Quick Action Button

```
Add a prominent "Process All" button (or "One-Click Process") at the top of the Overview page.
- Primary CTA style, blue/indigo
- Icon: play or lightning bolt
- Label: "Process All Pending"
- On hover: slight scale and shadow increase
```

---

## Phase 2: Comments Page

### 2.1 Filter Bar

```
Create a filter bar above the comments table with:
- Category dropdown: All | Positive | Neutral | Passive-Aggressive | Hostile | Spam
- Confidence dropdown: All | 90+ (auto) | 80-89 (auto) | <80 (human)
- Status dropdown: All | Pending | Auto-processed | Reviewed
- Date range: "Last 7 days" dropdown, or From/To date pickers
- User tag filter: All | loyal_fan | troll | spammer
- Search input: "Search comments..."
- Buttons: "Apply Filters" (primary), "Reset" (secondary)

Layout: Horizontal flex, wrap on mobile. Use chips or dropdowns.
```

### 2.2 Batch Action Bar (批量操作栏)

```
When one or more rows are selected, show a sticky bar above the table:
- "Selected N items" (e.g., "已选 12 条")
- Buttons: [Batch Approve] [Batch Decline] [Add to Blacklist] [Clear Selection]
- Primary style for Batch Approve, secondary for others
- On Batch Approve/Decline: show confirmation modal before executing
- On Add to Blacklist: show list of unique users to be blacklisted, confirm
```

### 2.3 Comments Table

```
Create a data table with columns:
- Checkbox (for bulk select)
- Comment (text, truncated, expandable)
- Category (badge)
- Confidence (number 0-100 with color: green 90+, yellow 70-89, orange 50-69, red <50)
- Recommended Action
- User Tag (loyal_fan, troll, etc.)
- Status (Pending, Auto-processed, Reviewed)
- Actions (View, Edit, Approve, Reject buttons)

Use 10 mock rows with realistic comment data:
- "finally a good explanation that doesnt hide confusion behind jargon thanks" — Positive — 95 — Reply or Ignore
- "what camera do you use for these videos" — Neutral — 97 — Reply
- "Great video but could be shorter lol" — Passive-Aggressive — 72 — Reply (De-escalate)
- "you're stupid and this content is garbage" — Hostile — 98 — Hide
- "CHECK OUT MY CHANNEL www.spam.com" — Spam — 99 — Report
(etc.)

Style: Clean table with row hover, sortable headers
```

### 2.4 Category Distribution Chart

```
Add a pie or donut chart showing comment distribution:
- Positive: 58%
- Neutral: 22%
- Passive-Aggressive: 14%
- Hostile: 3%
- Spam: 2%
- Off-Topic: 1%

Use the same color scheme as badges. Add a legend below.
```

### 2.5 Reply Preview Panel (expandable)

```
When user clicks a comment row, show a slide-out or expandable panel:
- Original comment (full text)
- AI classification: category, confidence, reasoning
- Suggested reply (if applicable)
- Buttons: "Approve & Send", "Edit & Send", "Reject"
- For human review items: show "Alternative interpretations" and uncertainty note
```

---

## Phase 3: Users Page

### 3.1 User Segments Overview

```
Create a section showing user behavior distribution:
- Loyal Fans: 45% — "80%+ positive comments, frequent engagement"
- Constructive Critics: 28% — "Mixed feedback with actionable suggestions"
- Casual Viewers: 22% — "Occasional comments, no clear pattern"
- Trolls: 3% — "50%+ negative/hostile comments"
- Spammers: 2% — "Promotional or repetitive content"

Use a horizontal bar chart or stacked progress bars. Color-code each segment.
```

### 3.2 Top Users Table

```
Create a table: "Top Commenters (This Month)"
Columns: # | Username | Comment Count | Category Distribution (mini bar) | Behavior Tag | Actions

Mock data:
1 | @TechFan99 | 32 | [94% Positive bar] | loyal_fan | View
2 | @CuriousMind | 28 | [78% Neutral bar] | new_visitor | View
3 | @HaterXYZ | 15 | [80% Hostile bar] | troll ⚠️ | Blacklist
4 | @CoolVibes | 12 | [100% Positive bar] | loyal_fan | View
5 | @SkepticJ | 10 | [60% PA bar] | critic | View

Add a warning badge for troll users.
```

### 3.3 Blacklist Section

```
Create a "Blacklist Management" card:
- Toggle: "Auto-blacklist when risk score >= 80"
- List of blacklisted users:
  | Username | Added | Reason | Actions |
  | @HaterXYZ | 2026-02-10 | auto_risk | Remove | Details |
  | @SpamBot1 | 2026-02-08 | auto_spam | Remove | Details |
- Buttons: "Export Blacklist", "Import", "Add Manually"
```

### 3.4 User Detail Modal

```
When "View" is clicked on a user, show a modal/side panel:
- Username and avatar placeholder
- Behavior tag: "Loyal Fan (score: 85/100)"
- Stats: Total comments (67), First seen (2025-08-15), Last seen (2026-02-11)
- Comment distribution: Positive 87%, Neutral 9%, PA 4%, Hostile 0%
- Activity: Avg 8.4 comments/month, Most active: Saturday, 20:00-22:00
- Recent comments (last 5): list with category badges
- Action buttons: "Mark as VIP", "Add to Blacklist", "View All Comments"
```

---

## Phase 4: AI Performance Page

### 4.1 Accuracy Overview Card

```
Create a summary card:
"AI Classification Accuracy: 84.2% (↑4.2% vs last month)"

Below: Accuracy by category (horizontal bars):
- Positive: 92% ████████████████████
- Neutral: 88% █████████████████
- Hostile: 95% ███████████████████
- Spam: 97% ████████████████████
- Passive-Aggressive: 72% ██████████████
- Off-Topic: 80% ████████████████
```

### 4.2 Confidence Calibration Chart

```
Create a section "Confidence Score Calibration":
- By Confidence Tier:
  - 90-100: 96.5% actual accuracy (612 comments)
  - 70-89: 83.2% actual accuracy (289 comments)
  - 50-69: 64.8% actual accuracy (87 comments)
  - 0-49: 42.1% actual accuracy (19 comments)

Use a bar chart or simple visual bars. Green for well-calibrated, red for poorly calibrated.
```

### 4.3 User-Friendly Score

```
Create a card "User-Friendly Score: 87% 👍"
- Sub-metrics:
  - Classification acceptance rate: 89%
  - Reply suggestion acceptance rate: 78%
  - One-click process usage: 65%
  - Auto-process undo rate: 2.3%
  - Processing speed improvement: 3.2x

Use a simple list with bullet points or mini progress bars.
```

### 4.4 Top Error Patterns

```
Create a section "Top Error Patterns (This Month)":
1. PA → Neutral (18 times) — "Subtle sarcasm, long comments"
2. Positive → Neutral (12 times) — "Weak positive words like 'nice', 'cool'"
3. Neutral → PA (8 times) — "'but' used for comparison, not criticism"
4. Non-English errors (5 times) — "Spanish, Portuguese positive words"

Each row: error type, count, brief description. Add "View Details" link.
```

---

## Mock Data Reference

### Sample Comments for Table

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

---

## Design Buzzwords (for consistency)

Use these when prompting Lovable for refinements:

- **Overall**: Clean, professional, developer-focused, data-driven, premium
- **Layout**: Card-based, generous padding, soft shadows, rounded corners (12px)
- **Colors**: Dark theme, soft blue accents, green (success), amber (warning), red (danger), purple (spam)
- **Typography**: Inter or similar sans-serif, clear hierarchy
- **Interactions**: Hover lift, subtle transitions, glassmorphism for nav
- **Data viz**: Minimal, readable, color-coded by category

---

## Suggested Build Order

1. **Start**: Quick Start Prompt (get basic layout + Overview)
2. **Then**: Add KPI cards, Processing Funnel, Live Stream
3. **Then**: Comments page with filters and table
4. **Then**: Users page with segments and blacklist
5. **Then**: AI Performance page with charts
6. **Polish**: Add modals, expandable panels, responsive tweaks

---

## Optional: Component-by-Component Prompts

If building piece by piece, use these as follow-up prompts:

**After Overview loads:**
```
Add a "Process All" button next to the KPI cards. Style: primary blue, with a lightning bolt icon. Label: "Process All Pending".
```

**For Comments page:**
```
Create a Comments page with a filter bar (Category, Confidence, Status, Date) and a table showing 10 mock comments with columns: Comment, Category badge, Confidence score, Action, User Tag, Status. Use the mock data from the spec.
```

**For Charts:**
```
Add a donut chart to the Overview showing comment distribution: Positive 58%, Neutral 22%, PA 14%, Hostile 3%, Spam 2%. Use green, gray, amber, red, purple for each segment.
```

---

*End of Lovable Prototype Specification*
