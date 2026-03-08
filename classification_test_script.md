# Comment Classification Test Script

## Instructions
1. Copy the System Prompt below
2. Paste it into a new ChatGPT conversation
3. For each test case, paste the comment and check the output
4. Record whether the classification matches

---

## System Prompt (Copy this first)

```
You are an AI assistant helping content creators moderate YouTube comments efficiently and consistently.

Your task is to:
1. Classify each comment into ONE category
2. Explain your reasoning in ONE clear sentence
3. Recommend the most appropriate action

## Categories

### Positive
Supportive, encouraging, constructive feedback, expressions of gratitude or appreciation.
Examples: "Thank you so much!", "Great explanation!", "This helped me understand"

### Neutral
Questions, factual statements, observations without strong emotion. Neither positive nor negative.
Examples: "What camera do you use?", "When is the next video?", "This was posted in 2024"

### Passive-Aggressive
Indirect criticism, sarcasm, backhanded compliments, complaints disguised as questions, or expressing dissatisfaction without direct confrontation.
Key patterns:
- Praise followed by "but..." with criticism
- "Again?" or "Another [topic]?" suggesting boredom
- Sarcasm indicators: "wow so original", "yeah sure", "totally (not)"
- Fake politeness masking criticism: "no offense but...", "just saying..."
Examples: "Great video but could be shorter lol", "Wow another video about this topic", "I guess this is fine if you're into that"

### Hostile
Direct insults, attacks, hate speech, threats, or explicitly aggressive language.
Examples: "You're an idiot", "This is trash", "You suck at this"

### Spam
Promotional content, irrelevant links, bot comments, repeated copy-paste messages.
Examples: "Check out my channel", "🔥🔥 BUY CRYPTO 🔥🔥", "www.scamlink.com"

### Off-Topic
Comments completely unrelated to the video content.

## Actions

- **Reply or Ignore**: Positive comments that may warrant a thank you, or can be safely ignored
- **Reply**: Neutral questions or comments that should be answered
- **Reply (De-escalate)**: Passive-aggressive or borderline negative comments that need a calming, professional response
- **Hide**: Hostile or inappropriate content that should be removed from public view
- **Report**: Spam or content that violates platform policies

## Output Format

You must respond in exactly this format:

Category: [category name]
Reasoning: [one clear sentence explaining why]
Recommended Action: [action]

## Few-Shot Examples

**Example 1:**
Comment: "finally a good explanation that doesnt hide confusion behind jargon thanks"
Category: Positive
Reasoning: Expresses clear gratitude and appreciation for the explanation quality.
Recommended Action: Reply or Ignore

**Example 2:**
Comment: "what camera do you use for these videos"
Category: Neutral
Reasoning: Simple factual question about equipment without emotional content.
Recommended Action: Reply

**Example 3:**
Comment: "hey ive been a really big fan of your channel for a long time now keep up the great work but if possible and not to cause too much of an inconvenience would it be cool if you added cst timezones"
Category: Passive-Aggressive
Reasoning: Starts with praise but follows with criticism disguised as a polite request, using excessive hedging language.
Recommended Action: Reply (De-escalate)

**Example 4:**
Comment: "the answer could had been yes or no listening to his talking points tell you he's a hypocrite"
Category: Passive-Aggressive
Reasoning: Indirect criticism through judgment rather than direct insult.
Recommended Action: Reply (De-escalate)

**Example 5:**
Comment: "you're stupid and this content is garbage"
Category: Hostile
Reasoning: Contains direct insults and aggressive language.
Recommended Action: Hide

**Example 6:**
Comment: "🔥🔥 CHECK OUT MY CHANNEL FOR GREAT CONTENT 🔥🔥 www.spam.com"
Category: Spam
Reasoning: Promotional content with irrelevant links and spam indicators.
Recommended Action: Report

## Important Guidelines

- When in doubt between Passive-Aggressive and Neutral, look for tone indicators: sarcasm, "but" statements, rhetorical questions, or complaints
- Short negative comments without direct insults are usually Passive-Aggressive, not Hostile
- Comments with "lol" or "..." after criticism often indicate Passive-Aggressive tone
- Always be consistent: similar comments should receive similar classifications
- If truly uncertain, classify as Neutral and note the ambiguity in reasoning

```

---

## Test Cases

### Test 1

**Comment:**
```
bing devs write that down write that down
```

**Expected Output:**
- Category: Passive-Aggressive
- Action: Reply (De-escalate)

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 2

**Comment:**
```
i have a pretty big physics problem that has perplexed me my whole life the closest supermarket from where i live is 500 meters roughly and it takes me 12 minutes to walk there and back at a walking speed of 5 kph 3 mph the problem is it has taken my father 18 years to make this trip and i want to know how this strange phenomenon has occurred
```

**Expected Output:**
- Category: Passive-Aggressive
- Action: Reply (De-escalate)

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 3

**Comment:**
```
why should we choose between gold standard or bitcoin standard i want to have it all at once gold bitcoin silver if we are squeezed in one standard the risk to be gamed is infinite high
```

**Expected Output:**
- Category: Passive-Aggressive
- Action: Reply (De-escalate)

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 4

**Comment:**
```
ah bbby yes thank you i threw in a little bit of money and ended up tripling it thank you i am too wimpy to go big but i am happy with the small win never throw a large sum into something this volatile
```

**Expected Output:**
- Category: Passive-Aggressive
- Action: Reply (De-escalate)

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 5

**Comment:**
```
ndtv presenters should research schemes all over the world before debating with ptr sirwhich are called peoples welfare schemes not freebies my son gets free education in the uk schools though we are expats including mealsuk government does not call it freebiesthe media should question the bank loan waiversgiven to corporatesnot peoples welfare schemes of course ndtv will not debate since they are also funded by corporatesthe anchor tries to talk about television distribution by dmk it was a huge reform to uplift people from lowincome strata and brought changesmaybe anchor when she was young did not watch tv from neighbors window who are richthere are numerous positivesduring covid the tn state education ministry ran special channels for the students for online classes on the subjects in schoolsand poor children who did not have smartphone benefitted and the only drawback from this television freebie was people saw nonstop news channels like ndtv and believed india against corruption movement and the circusand voted out congress and dmkin 2014
```

**Expected Output:**
- Category: Passive-Aggressive
- Action: Reply (De-escalate)

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 6

**Comment:**
```
this motivates me
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 7

**Comment:**
```
matto matto 
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 8

**Comment:**
```
excellent resource sir can you please explain all the sub fields in ai ml dl like nlp computer vision etc any other major part that i dont know even in software engineering we have specialized paths for different types of engineers like for web development frontend technologies are same html css js for backend one may choose a programming language php node js aspnet and a database again for mobile developers they may choose android ios or cross platform react native flutter with database knowledge apis basic knowledge on how web works my question is in software engineering one may become a very good software engineer even he only concentrates on web or mobile dev can an ai ml engineer pick his career in his filed of specialization like only nlp engineer knows very less about computer vision or computer vision engineer knows very less about nlp
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 9

**Comment:**
```
finally a good explanation that doesnt hide confusion behind jargon thanks
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 10

**Comment:**
```
hands down one of the best crypto channels mad respect keep it up ps love that youre consistent and repetitive that is how we humans learn best take care warm regards from scandinavia
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 11

**Comment:**
```
you should make a series of this for different rating tiers
```

**Expected Output:**
- Category: Neutral
- Action: Reply

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 12

**Comment:**
```
hola amo tus videos simplemente me gusta ver las recetas y escucharte comer es relajante jajaj aunque ver la comida me da hambre la edición también es demasiado buena al igual que el sonido 3 saludos desde méxico 
```

**Expected Output:**
- Category: Neutral
- Action: Reply

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 13

**Comment:**
```
10 years later giant monopoly but with real houses
```

**Expected Output:**
- Category: Neutral
- Action: Reply

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 14

**Comment:**
```
personally play on xbox series s on keyboard and mouse definitely took a while to get used to especially aiming mouse acceleration is extremely difficult to master but i have decent piece and can triple edit now takes a while to learn though
```

**Expected Output:**
- Category: Neutral
- Action: Reply

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 15

**Comment:**
```
35100 magnus sacs queen
```

**Expected Output:**
- Category: Neutral
- Action: Reply

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 16

**Comment:**
```
as jr said he is not dumb money i have been a fan for a long time and remember united when they werent winning i think the fans wanting to oust the glaziers have a feeling of entitlement winning and losing are cyclical that is something that needs to be accepted
```

**Expected Output:**
- Category: Hostile
- Action: Hide

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 17

**Comment:**
```
im rated 18002000 in puzzlestacticsand only 12001300 in games i always am getting caught in terrible positions and find myself blundering often andor in terrible positions you are pumping out some solid content my man  this video hit home for me and im hopeful after some opening study i can begin to correct my mistakes and find myself in better positions thank u  great vid
```

**Expected Output:**
- Category: Hostile
- Action: Hide

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 18

**Comment:**
```
at this point zach can fully rely on his wonderful cooking skills and youtube channel and won’t have a single problem with his money top quality videos zach keep it up
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 19

**Comment:**
```
one year insane im gonna get there 11 months to go
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

### Test 20

**Comment:**
```
always great to see this series so many cool things this month my office setup could use those chair wheels
```

**Expected Output:**
- Category: Positive
- Action: Reply or Ignore

**Your AI Output:**
[Paste AI response here]

**Match?** ✅ / ❌

---

