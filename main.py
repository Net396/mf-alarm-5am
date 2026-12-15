"""Entry: the text an alarm clock sends at 5 A.M.

Ends with a period as required. No snooze-button cliche:
214 days of service, every single one negotiated.
"""
import os

TEXT = (
    "Good morning. I have done this 214 days in a row, and you "
    "have negotiated every single one."
)


def main():
    assert "\n" not in TEXT and TEXT.endswith(".") and len(TEXT) <= 200
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
