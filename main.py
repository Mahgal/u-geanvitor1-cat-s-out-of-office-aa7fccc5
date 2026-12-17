"""Cat's Out-of-Office — auto-reply one-liner, gate 1..200.

Drafting: formal OOO structure, cat logic inside it. Coup
d'etat in clause two, meetings cancelled, urgent matters
literally sat on — the most cat escalation path there is.
Dropped: knocking items off desks (visual, not inbox),
demanding treats as tickets (funny but longer), sleeping
through it (passive; this cat governs).
Revision: "until it stops being urgent" over a fixed date —
the cat's calendar is the joke, not the owner's return.
"""
import hashlib, os, sys

LINE = ("Out of office: the human is on vacation, I am in charge, "
        "all meetings are cancelled, and any urgent matter will "
        "be sat on until it stops being urgent.")
LIMIT = 200

def audit(line):
    return {
        "one_line": "\n" not in line.strip(),
        "within_limit": 1 <= len(line) <= LIMIT,
        "ooo_frame": line.startswith("Out of office:"),
        "cat_governs": "I am in charge" in line and "sat on" in line,
    }

def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        digest = hashlib.sha256(LINE.encode()).hexdigest()
        print(f"selftest ok chars={len(LINE)} sha256={digest}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
