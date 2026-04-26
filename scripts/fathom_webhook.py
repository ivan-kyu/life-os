#!/usr/bin/env python3
"""
Fathom.AI webhook receiver — auto-summarizes client meeting transcripts.

Listens for POST /webhook/fathom, extracts the transcript, calls Claude to
summarize and generate TODOs, then prepends the result to:
  Career/Agency/Prospects/Meeting Transcription Summaries.md

Setup:
  pip install flask anthropic
  export ANTHROPIC_API_KEY=your_key_here
  export VAULT_PATH=/path/to/your/life-os          # defaults to parent of this script
  export WEBHOOK_SECRET=your_fathom_secret          # optional but recommended
  python scripts/fathom_webhook.py

Fathom webhook config:
  Set your endpoint URL in Fathom → Settings → Integrations → Webhooks
  Event type: call_completed
"""

import hashlib
import hmac
import json
import os
import sys
from datetime import datetime
from pathlib import Path

import anthropic
from flask import Flask, abort, jsonify, request

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

VAULT_PATH = Path(os.environ.get("VAULT_PATH", Path(__file__).parent.parent))
SUMMARIES_FILE = VAULT_PATH / "Career/Agency/Prospects/Meeting Transcription Summaries.md"
OFFERS_FILE = VAULT_PATH / "Career/Business/Offers.md"
CURRENT_PLAN_FILE = VAULT_PATH / "Career/Business/Current Plan.md"
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "")


# ---------------------------------------------------------------------------
# Fathom payload extraction
# ---------------------------------------------------------------------------

def extract_from_fathom(payload: dict) -> dict:
    """
    Pull the fields we need from a Fathom call_completed webhook payload.
    Fathom's schema: https://fathom.video/docs/webhooks

    Returns a normalized dict with: transcript, title, date, attendees.
    """
    # Fathom wraps everything under a "call" key
    call = payload.get("call", payload)

    transcript = (
        call.get("transcript")
        or call.get("transcription")
        or call.get("full_transcript")
        or ""
    )

    title = call.get("title") or call.get("name") or "Untitled Meeting"

    # ISO date string or Unix timestamp
    raw_date = call.get("started_at") or call.get("date") or call.get("created_at")
    if isinstance(raw_date, (int, float)):
        date = datetime.utcfromtimestamp(raw_date).strftime("%d %b %Y")
    elif isinstance(raw_date, str):
        try:
            date = datetime.fromisoformat(raw_date.replace("Z", "+00:00")).strftime("%d %b %Y")
        except ValueError:
            date = raw_date
    else:
        date = datetime.utcnow().strftime("%d %b %Y")

    attendees = call.get("attendees") or call.get("participants") or []
    if isinstance(attendees, list):
        attendees = [
            a.get("name") or a.get("email") or str(a)
            for a in attendees
            if isinstance(a, dict)
        ] or attendees

    return {
        "transcript": transcript,
        "title": title,
        "date": date,
        "attendees": attendees,
    }


# ---------------------------------------------------------------------------
# Context loading
# ---------------------------------------------------------------------------

def read_file_safe(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return f"[File not found: {path.name}]"


# ---------------------------------------------------------------------------
# Claude summarization
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """\
You are a sharp business analyst embedded in a sales workflow.
You receive client/prospect meeting transcripts and produce structured summaries
with concrete next steps. Be direct. No fluff. Name what the call revealed —
including if a prospect is a poor fit.
"""

def build_user_prompt(data: dict, offers: str, current_plan: str) -> str:
    attendees_line = ", ".join(data["attendees"]) if data["attendees"] else "unknown"
    return f"""\
Process this client/prospect meeting transcript and produce a structured summary entry.

## Business context

### Current Plan
{current_plan}

### Offers
{offers}

## Meeting metadata

- Title: {data["title"]}
- Date: {data["date"]}
- Attendees: {attendees_line}

## Transcript

{data["transcript"]}

---

Produce the summary entry in exactly this markdown format:

---

## [Prospect Name] — [Company] | {data["date"]}

**Stage:** [Discovery / Follow-up / Proposal / Closing / Other]

### Summary

[2-4 sentences. What was the call about, what was the energy like, where does this
prospect stand. Be direct — not a transcript recap, a read on the situation.]

### Key signals

- **Pain points:** [bullet per pain point, in their words where possible]
- **Interests:** [what engaged or excited them]
- **Objections/concerns:** [friction or hesitation raised, or "none raised"]
- **Decisions made:** [anything committed to, or "none"]

### Open questions

- [anything unresolved or that needs clarifying before the next step]

### TODO

- [ ] [specific action — tied to the current offer or plan — with implicit deadline if relevant]
- [ ] [next action]
- [ ] [next action]

---

Rules for TODO items:
- Ground every TODO in the Offers and Current Plan above
- Be specific: who does what, and roughly when
- Skip generic tasks like "follow up" or "send email" unless you name exactly what to send
- If the prospect is a poor fit, say so in a TODO: "[ ] Qualify out — [reason]. No further follow-up needed."
"""


def summarize_transcript(data: dict) -> str:
    offers = read_file_safe(OFFERS_FILE)
    current_plan = read_file_safe(CURRENT_PLAN_FILE)

    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": build_user_prompt(data, offers, current_plan)}
        ],
    )

    return message.content[0].text.strip()


# ---------------------------------------------------------------------------
# File update
# ---------------------------------------------------------------------------

FILE_HEADER = """\
# Meeting Transcription Summaries

> Most recent meetings first. Auto-updated after each client or prospect call.
"""


def prepend_to_summaries(entry: str) -> None:
    SUMMARIES_FILE.parent.mkdir(parents=True, exist_ok=True)

    existing = ""
    if SUMMARIES_FILE.exists():
        existing = SUMMARIES_FILE.read_text(encoding="utf-8")

    # Strip the header if present so we can rebuild it cleanly
    body = existing
    if existing.startswith("# Meeting Transcription Summaries"):
        # Drop the header block (up to first blank line after the blockquote)
        lines = existing.splitlines(keepends=True)
        skip = 0
        for i, line in enumerate(lines):
            if i >= 3:  # past the header and blockquote
                if line.strip():
                    skip = i
                    break
        body = "".join(lines[skip:])

    new_content = FILE_HEADER + "\n" + entry + "\n\n" + body.lstrip()
    SUMMARIES_FILE.write_text(new_content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Webhook signature verification
# ---------------------------------------------------------------------------

def verify_signature(payload_bytes: bytes, signature_header: str) -> bool:
    if not WEBHOOK_SECRET:
        return True  # verification disabled
    expected = hmac.new(
        WEBHOOK_SECRET.encode(), payload_bytes, hashlib.sha256
    ).hexdigest()
    # Fathom sends "sha256=<hex>" in X-Fathom-Signature
    provided = signature_header.replace("sha256=", "")
    return hmac.compare_digest(expected, provided)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/webhook/fathom", methods=["POST"])
def fathom_webhook():
    payload_bytes = request.get_data()

    sig = request.headers.get("X-Fathom-Signature", "")
    if not verify_signature(payload_bytes, sig):
        abort(401, "Invalid signature")

    try:
        payload = json.loads(payload_bytes)
    except json.JSONDecodeError:
        abort(400, "Invalid JSON")

    # Only process call_completed events
    event_type = payload.get("event") or payload.get("type") or ""
    if event_type and event_type not in ("call_completed", "call_ended", "recording_ready"):
        return jsonify({"status": "skipped", "reason": f"event type '{event_type}' ignored"}), 200

    data = extract_from_fathom(payload)

    if not data["transcript"]:
        return jsonify({"status": "skipped", "reason": "no transcript in payload"}), 200

    entry = summarize_transcript(data)
    prepend_to_summaries(entry)

    print(f"[fathom_webhook] Logged summary for: {data['title']} ({data['date']})")
    return jsonify({"status": "ok", "meeting": data["title"]}), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


# ---------------------------------------------------------------------------
# Manual test endpoint — POST /test with {"transcript": "...", "title": "..."}
# ---------------------------------------------------------------------------

@app.route("/test", methods=["POST"])
def test_summarize():
    """
    For local testing without a real Fathom webhook.
    POST a JSON body with at minimum a "transcript" field.
    """
    body = request.get_json(force=True) or {}
    body.setdefault("title", "Test Meeting")
    body.setdefault("date", datetime.utcnow().strftime("%d %b %Y"))
    body.setdefault("attendees", [])

    if not body.get("transcript"):
        abort(400, "Missing 'transcript' field")

    entry = summarize_transcript(body)
    prepend_to_summaries(entry)

    return jsonify({"status": "ok", "entry": entry}), 200


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    if "ANTHROPIC_API_KEY" not in os.environ:
        print("ERROR: ANTHROPIC_API_KEY environment variable not set.", file=sys.stderr)
        sys.exit(1)

    port = int(os.environ.get("PORT", 5055))
    print(f"Fathom webhook receiver listening on port {port}")
    print(f"Vault path: {VAULT_PATH}")
    print(f"Summaries file: {SUMMARIES_FILE}")
    print(f"Signature verification: {'enabled' if WEBHOOK_SECRET else 'disabled'}")
    app.run(host="0.0.0.0", port=port)
