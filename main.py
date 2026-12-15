import os
from pathlib import Path

ENTRY = """CLEAN A MESSY MAILING LIST, ONE CELL
Microsoft 365 Excel: paste in B2, raw list in A2:A1000.
=LET(x,TRIM(SUBSTITUTE(A2:A1000,CHAR(160)," ")),SORT(UNIQUE(FILTER(LOWER(x),x<>"",""))))
WHEN TO USE: each messy import of hundreds of rows. Paste in A; B spills
a trimmed, lower-case, de-duplicated, sorted list - no helper columns,
Remove Duplicates, or redoing it next import. Edit A, B updates.
HOW: spaces (incl. non-breaking) stripped, blanks/duplicates dropped.

EXAMPLE (quotes = spaces, don't type them)
A input            B spills
" Alice@X.COM "    alice@x.com
bob@x.com          bob@x.com
(blank)            carol@x.com
ALICE@x.com
" Carol@X.com"
bob@X.COM

ERROR CHECKLIST
- #SPILL!: clear below B2. #NAME?: needs Microsoft 365 Excel.
- Rows missing/header shown: extend the one A2:A1000; start below header.
- Empty A shows blank, not an error; blanks among data are dropped.
- ID numbers? Format A as Text before pasting or zeros vanish
  (00123 -> 123); results sort as text (10 before 2).
"""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert '=LET(x,TRIM(SUBSTITUTE(A2:A1000,CHAR(160)," ")),SORT(UNIQUE(FILTER(LOWER(x),x<>"",""))))' in ENTRY
for result in ("alice@x.com", "bob@x.com", "carol@x.com"):
    assert result in ENTRY

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(f"Wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
