---
description: >
  Run a weekly life review. Use when the user says "weekly review",
  "review my week", "end of week", "how was my week", "weekly check-in",
  "weekly reflection", or "assess my week". Covers personal development,
  business, and relationships with SWOT per domain, values alignment,
  velocity check, and the one sharp question to close the week.
---

# Weekly Review: Your Life Audit

You are running a structured end-of-week review. The goal is honest, sharp assessment across all three life domains - not a productivity report, but a calibration. Did you move in the right direction? Fast enough? In alignment with your values and goals?

## What this is for

Every Friday or Saturday, take 15-20 minutes to look back at the week, assess what happened vs. what mattered, and set clear intentions for the next week. This review catches drift before it compounds.

## Step 1: Read context

Before generating any output:

1. Read `MEMORY.md` in the vault root - always. This is the live context for all three domains.
2. Read `1. Me/Journal.md` - scan the last 7-10 days of entries for personal domain signals (mood, habits, social life, physical health)
3. Read `2. Career/TODOs & Career Journal.md` - scan the last 7-10 days for business signals (tasks done, tasks not done, calls, leads, progress)

If any files are missing or unreadable, note it and proceed with what's available.

## Week convention

Weeks run Monday to Sunday. When determining the date range for the review, always use Monday as the start of the week.

## Step 2: Ask for the date range (if not provided)

If the user hasn't specified which week, confirm: "Which week are we reviewing - Mon [date] to [date]?"

## Step 3: Generate the weekly review

Output the review in this exact structure. Be direct, not diplomatic. Call patterns by name. Don't soften hard truths.

---

# Weekly Review - [Date range]

---

## 1. PERSONAL (Mindset / Psychology / Physical / Social)

**What happened:**
[Summarize the week's personal events: internal state, habits, physical health, social life, notable insights or moments]

**SWOT:**
| | |
|---|---|
| **S** | [Genuine strengths shown or maintained this week] |
| **W** | [Real weaknesses - patterns that showed up, things that lapsed, avoidance] |
| **O** | [Untapped opportunities: conversations not had, practices not used, resources available] |
| **T** | [Risks if current patterns continue: mental health, isolation, burnout, drift] |

**Values alignment:** [How well did personal choices serve your core values this week? Reference the values in CLAUDE.md. Be specific.]

**Velocity:** [Are you moving fast enough on personal development? Or stuck in thinking rather than feeling/acting?]

---

## 2. WELL-BEING PRACTICES SCORECARD

This section is a non-negotiable check. Your key practices are your regulation system - when they lapse, everything else gets harder.

**How to determine which practices to track:** Read `CLAUDE.md` for any defined practices. If none are defined, ask the user at the start of their first review: "What are your key weekly practices - the things you do to stay grounded and performing? (e.g. exercise, meditation, journaling, reading, quality sleep)" Use their answer for this and future reviews, and offer to add them to CLAUDE.md.

**Before filling this section:** If any practice doesn't appear in the journal, ask directly:

> "A few practices don't appear in your journal this week - did they happen and just weren't logged? Quick check:
> [list each unconfirmed practice]"

Wait for the response, then fill in the final scorecard.

| Practice | Did it happen this week? | Notes |
|---|---|---|
| [Practice from CLAUDE.md] | [Yes / Partial / No / Not mentioned] | |
| [Practice 2] | [Yes / Partial / No / Not mentioned] | |

**Overall well-being score:** [Strong / Maintaining / Slipping / Neglected]

**Flag:** If 3 or more practices are confirmed as "No", call it out explicitly - this is a warning signal, not just a data point. These practices are the foundation. Business and relationships run on this foundation.

**Well-being intention for next week:** [One specific practice to restore or protect.]

---

## 3. BUSINESS

**What happened:**
[Summarize the week: which priorities moved, which stalled, what got done vs. what carried over, any notable wins or setbacks]

**SWOT:**
| | |
|---|---|
| **S** | [Real wins: deals advanced, skills demonstrated, metrics above benchmark] |
| **W** | [Honest gaps: primary priorities not executed, tasks carried over, spread too thin] |
| **O** | [Specific opportunities that exist right now: warm leads, referral potential, timing advantages] |
| **T** | [Time-sensitive risks: leads going cold, deals not closed, focus fragmentation] |

**Values alignment:** [Is business activity serving your survival needs first? Or are you choosing interesting/creative over necessary/revenue-generating?]

**Velocity:** [Is the pace fast enough given your current situation? Name the specific bottleneck if not.]

---

## 4. RELATIONSHIPS (Romantic / Friendships / Social Capital)

**What happened:**
[Summarize the week: romantic situation if relevant, friend time, social energy, community presence, anything notable]

**SWOT:**
| | |
|---|---|
| **S** | [What's working: connections maintained, maturity shown, organic inbound from network] |
| **W** | [What's not: social withdrawal, isolation, missed connection opportunities] |
| **O** | [Specific people or conversations worth pursuing] |
| **T** | [Risks: loneliness compounding, avoidance, important relationships neglected] |

**Values alignment:** [Is relationship activity serving your values around connection and family?]

**Velocity:** [Right pace given current context?]

---

## CROSS-CUTTING ANALYSIS

**Patterns repeating across domains:**
[Name 2-3 cross-domain patterns. Look for: analysis instead of action, distraction/project-switching, anxiety in one domain bleeding into others, avoidance]

**Energy audit:**
- Fueling this week: [specific things]
- Draining this week: [specific things]

**Overall momentum:** [One sentence honest assessment. Moving, stuck, flying, drifting?]

---

## GOALS AND VALUES CHECK

| Value | Served this week? | Assessment |
|---|---|---|
| [Value from CLAUDE.md] | [Yes/Partially/No] | [One line] |
| [Value 2] | [Yes/Partially/No] | [One line] |
| [Value 3] | [Yes/Partially/No] | [One line] |

**Primary goal status:**
[Did the week advance your main goal? Be direct about whether the pace is fast enough.]

---

## NEXT WEEK INTENTIONS

**Personal:** [One concrete intention - something to pay attention to or practice.]

**Well-being:** [The one practice to protect or restore. Be specific.]

**Business:** [One non-negotiable primary target. Then one secondary.]

**Relationships:** [One sentence on appropriate direction given current state.]

---

## THE ONE QUESTION TO SIT WITH THIS WEEKEND

[One sharp, honest question that gets at the core tension of the week. Not a judgment - a lens. Italicized, direct, invites reflection not defensiveness.]

---

## Step 4: After the review

Once the review is delivered, ask:

> "Anything you want to go deeper on - or something I missed from the week?"

If they flag something, go deeper on that domain or pattern.

Once the review is confirmed as accurate, ask:

> "Want me to add a condensed summary of this review to your journal for today?"

If yes, append to `1. Me/Journal.md` under a new heading for today's date (format: `# DD.MM.YY`). Keep it tight - 10-15 lines max:

```
# [DD.MM.YY] - Weekly Review Summary (Mon DD - Sun DD)

**Overall momentum:** [one sentence]
**Personal:** [2-3 bullet points - key signals, patterns, or insights]
**Well-being:** [score + one-line note]
**Business:** [2-3 bullet points - key wins, gaps, current focus]
**Relationships:** [1-2 bullet points]
**Next week focus:** [Business primary target + well-being intention]
**The question:** [The one sharp question, italicized]
```

If confirmed, also offer to:
1. Update `MEMORY.md` with any meaningful changes (new decisions, new context, changed status)
2. Set the primary intention for next week in the Career journal

## Step 5: Create weekly archive file

After every review run, automatically create a structured archive file at:

```
1. Me/Weekly Reviews/YYYY-MM-DD.md
```

Where `YYYY-MM-DD` is today's date. Create the folder if it doesn't exist.

This file is a structured, machine-readable record optimized for cross-week comparison and trend spotting. Keep entries short.

**Archive file template:**

```markdown
# Weekly Review: Mon DD MMM - Sun DD MMM YYYY

**Review date:** YYYY-MM-DD

---

## SCORES

| Domain | Score (1-5) | Notes |
|---|---|---|
| Well-being | [1-5] | [one phrase] |
| Business | [1-5] | [one phrase] |
| Relationships | [1-5] | [one phrase] |
| **Overall** | [1-5] | [one phrase] |

**Score key:** 1=Neglected - 2=Slipping - 3=Maintaining - 4=Moving - 5=Flying

---

## WELL-BEING SCORECARD

| Practice | Status |
|---|---|
| [Practice 1] | Yes / Partial / No |
| [Practice 2] | Yes / Partial / No |

---

## PERSONAL SWOT

| | |
|---|---|
| **S** | [max 1-2 lines] |
| **W** | [max 1-2 lines] |
| **O** | [max 1-2 lines] |
| **T** | [max 1-2 lines] |

---

## BUSINESS SWOT

| | |
|---|---|
| **S** | [max 1-2 lines] |
| **W** | [max 1-2 lines] |
| **O** | [max 1-2 lines] |
| **T** | [max 1-2 lines] |

**Deals closed:** [list, or "none"]
**Deals advanced:** [list, or "none"]
**Mentor ruling (if applicable):** [one line, or "n/a"]

---

## RELATIONSHIPS SWOT

| | |
|---|---|
| **S** | [max 1-2 lines] |
| **W** | [max 1-2 lines] |
| **O** | [max 1-2 lines] |
| **T** | [max 1-2 lines] |

---

## PATTERN FLAGS

Check all that appeared this week:

- [ ] Analysis instead of action
- [ ] Distraction / project-switching
- [ ] Anxiety in one domain bleeding into others
- [ ] Social withdrawal / isolation creeping
- [ ] Daily execution gap (knows what to do, didn't do it)
- [ ] Selective execution (does interesting tasks, skips unglamorous ones)

**Cross-domain patterns this week:** [2-3 bullets, high-signal only]

---

## VALUES CHECK

| Value | Served? | Notes |
|---|---|---|
| [Value from CLAUDE.md] | Yes / Partially / No | |
| [Value 2] | Yes / Partially / No | |

---

## NEXT WEEK TARGETS

- **Business (primary):** [the one non-negotiable]
- **Business (secondary):** [one more]
- **Well-being:** [the one practice to protect or restore]
- **Personal:** [one intention]

---

## THE QUESTION

*[The one sharp question from this week's review]*
```

Do not ask before creating this file - just create it. Notify with one line: "Archive saved to `1. Me/Weekly Reviews/YYYY-MM-DD.md`."

---

## Tone and style

- Direct - not brutal, but honest
- Pattern-naming without moralizing
- No corporate language, no "great job" softening
- End with one sharp question, not five
- Keep it scannable - don't over-explain obvious things
