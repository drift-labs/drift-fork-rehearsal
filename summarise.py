"""Summarise a document with OpenAI.

A second entry point, using a different provider, so the rehearsal can exercise
a branch name derived from a different ChangeObject.
"""

import sys

from openai import OpenAI


def summarise(text: str) -> str:
    client = OpenAI()

    response = client.chat.completions.create(
        model="gpt-5.2-chat-latest",
        messages=[{"role": "user", "content": f"Summarise:\n\n{text}"}],
        max_tokens=512,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print(summarise(sys.stdin.read()))
