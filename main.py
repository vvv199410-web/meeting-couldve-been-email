import os

ENTRY = (
    'Respectfully declining: everything in this one-hour meeting fits in the subject line of this email, and I just proved it by writing this sentence instead of attending.'
)


def main():
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
