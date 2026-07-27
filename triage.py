"""Triage an inbox of support messages into categories.

Reads newline-delimited messages on stdin and asks the model to label each one.
The model identifier is a literal at the call site, which is the shape drift's
R1 remediation targets.
"""

import sys

import anthropic

CATEGORIES = ("billing", "bug", "feature-request", "other")


def triage(messages: list[str]) -> str:
    client = anthropic.Anthropic()
    joined = "\n".join(f"- {m}" for m in messages)

    reply = client.messages.create(
        model="claude-opus-4-1-20250805",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"Label each message as one of {CATEGORIES}:\n\n{joined}",
        }],
    )
    return reply.content[0].text


if __name__ == "__main__":
    lines = [line.strip() for line in sys.stdin if line.strip()]
    if not lines:
        raise SystemExit("usage: triage.py < messages.txt")
    print(triage(lines))
