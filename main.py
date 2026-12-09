"""Honest "This Meeting Could've Been an Email" Reply: /output/entry.txt.

The reply: a polite decline that makes its own point — everything in
the one-hour meeting fits in an email subject line, and this sentence
just proved it by replacing the meeting.
"""

import os

ENTRY = (
    'Respectfully declining: everything in this one-hour meeting fits in the subject line of this email, and I just proved it by writing this sentence instead of attending.'
)


def validate(text):
    """The gate: one sentence of at most 240 characters."""
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.endswith(".") and text.count(".") == 1, "must be one sentence"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
