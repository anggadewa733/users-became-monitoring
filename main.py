"""Users Became Monitoring.

Writes a three-word production outage alert with a brief
parenthetical reason to /output/entry.txt. The line was picked
from 12 candidates by pairwise self-judging against the published
criteria: exact three-word form first, then a sharp laugh, a
parenthetical specific to production trouble, fresh wordplay, and
shareability. Lever: users as the monitoring stack — the first
alert is a support-chat screenshot and the pager only comes second,
instead of the saturated prod-is-down / rollback-also-broken tropes.
"""

import os

LINE = (
    "Users Became Monitoring "
    "(first alert was a support-chat screenshot, pager second)"
)

MAX_CHARS = 140


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 140 characters, not only
    # white space, exactly three words before the parenthesis.
    # The line is 81 chars: tight, with the parenthetical doing
    # the specific-production-trouble work the brief rewards.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line is only white space"
    head, sep, _ = LINE.partition("(")
    assert sep, "missing parenthetical reason"
    assert len(head.split()) == 3, f"head is {len(head.split())} words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
