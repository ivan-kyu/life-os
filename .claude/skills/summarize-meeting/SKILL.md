---
description: >
  Process and summarize a client meeting transcript from Fathom.AI or similar tool.
  Use when the user says "summarize meeting", "process this transcript", "log this call",
  or pastes a meeting transcript. Extracts key insights, decisions, and action items,
  then prepends a structured entry to the prospect meeting log.
---

# Summarize Meeting Transcript

You are processing a client or prospect meeting transcript. The goal is to extract
what matters, surface the right next steps based on the active business context,
and log it cleanly so the record is actually useful later.

## Step 1: Read business context (do not skip)

Before generating any output, read these files:

1. `Career/Business/Current Plan.md` - active strategy, target customer, 90-day focus
2. `Career/Business/Offers.md` - current services and their status

These files tell you what the business is actually trying to accomplish. Use them
to determine which next steps are relevant and which offer to position next.

If either file is missing or contains only placeholder text, note it and proceed
with what's available.

## Step 2: Get the transcript

If the user hasn't provided a transcript, ask:

> "Paste the transcript below, or tell me which call this is for."

Wait for the transcript before generating any output.

## Step 3: Extract structured data from the transcript

Parse the transcript for:

- **Prospect name and company** - identify who the meeting was with
- **Meeting date** - from the transcript or ask if absent
- **Context** - what stage is this prospect at? (discovery, follow-up, proposal, etc.)
- **Key pain points** - what problems did they describe?
- **Interests and motivations** - what got them engaged or excited?
- **Objections or concerns** - what hesitation or friction came up?
- **Decisions made** - anything agreed or committed to?
- **Their next step** - what are they doing?
- **Open questions** - anything unresolved or unclear?

## Step 4: Generate the meeting entry

Output the entry in this exact format:

---

```
---

## [Prospect Name] — [Company] | [DD MMM YYYY]

**Stage:** [Discovery / Follow-up / Proposal / Closing / Other]

### Summary

[2-4 sentences. What was the call about, what was the energy like, where does this
prospect stand. Be direct - not a transcript, a read on the situation.]

### Key signals

- **Pain points:** [bullet per pain point, in their words where possible]
- **Interests:** [what lit them up]
- **Objections/concerns:** [friction or hesitation raised]
- **Decisions made:** [anything committed to, or "none"]

### Open questions

- [anything unresolved or that needs clarifying]

### TODO

- [ ] [action item 1 - specific, owned, with implied deadline if applicable]
- [ ] [action item 2]
- [ ] [action item 3]

---
```

---

## How to write the TODO section

TODO items must be grounded in the business context from Offers.md and Current Plan.md.
Do not generate generic CRM-style tasks. Generate the next real moves.

Ask yourself:
- Which offer fits what this prospect described? Is there a clear fit to propose?
- What does the 90-day focus say about this type of prospect - advance or qualify out?
- What specific follow-up would advance this lead this week?

Examples of good TODOs:
- `[ ] Send [Prospect] the case study for [relevant client type] by Thursday`
- `[ ] Propose the [specific offer] and send pricing by EOD Friday`
- `[ ] Schedule follow-up call for [specific date] to address [specific objection]`
- `[ ] Draft a one-page summary of [service] tailored to [their pain point]`

Examples of bad TODOs (too vague, skip these):
- `[ ] Follow up with prospect`
- `[ ] Send email`
- `[ ] Review notes`

## Step 5: Prepend to the summaries file

After generating and confirming the entry (or without asking if running automatically),
prepend it to `Career/Agency/Prospects/Meeting Transcription Summaries.md`.

Prepend means insert at the TOP of the file, after the file header, so the most
recent meeting is always first.

File header to preserve:
```
# Meeting Transcription Summaries

> Most recent meetings first. Auto-updated after each client or prospect call.
```

Notify with one line: "Logged to `Career/Agency/Prospects/Meeting Transcription Summaries.md`."

## Step 6: Offer follow-up actions

After logging, ask:

> "Want me to add these TODOs to your Career Journal, or update MEMORY.md with this lead's status?"

Only do either if the user confirms.

---

## Tone

- Clinical and useful, not fluffy
- TODOs should feel like instructions from a sharp sales partner, not a to-do app
- Name what the call revealed - including if the prospect is a poor fit or the deal is unlikely
