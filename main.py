"""Emit the Node.js CSV deduplication program as the competition entry.

Design notes, in my own words:

The program I am shipping is deliberately a single streaming pass.
It finds the one ``.in`` file in ``/input``, reads it as UTF-8, and
splits on the newline character.  A single trailing empty element
left behind by a final newline is discarded, so it never becomes a
phantom row.  The first line is the header and is always kept,
even if some later row happens to equal it, because the header is
never inserted into the seen-set.

Every following row is tested exactly once.  Rather than calling
``has`` and then ``add`` (two hash lookups), I record the set size,
add the row, and keep the row only when the size grew.  That makes
"first occurrence wins" fall out naturally while preserving the
original order of the survivors.  Rows are compared whole, so a
carriage return left by CRLF input stays part of the comparison,
which is the safest interpretation for a byte-oriented dedupe.

Empty input produces an empty output file instead of a lone
newline; non-empty output always ends with exactly one newline.
"""

import os

# The entry is assembled line by line so each line stays short,
# readable, and easy to audit against the reasoning above.
LINES = [
    "import{readdirSync,readFileSync,writeFileSync}from'node:fs';",
    "// One pass, one hash per row: add() then compare size.",
    "const id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);",
    "const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');",
    "if(lines.at(-1)==='')lines.pop();",
    "const[header,...rows]=lines,seen=new Set(),out=header===undefined?[]:[header];",
    "for(const row of rows){const n=seen.size;seen.add(row);if(seen.size>n)out.push(row)}",
    "writeFileSync(`/output/${id}.out`,out.length?out.join('\\n')+'\\n':'');",
]

ENTRY = "\n".join(LINES) + "\n"


def main() -> None:
    """Write ENTRY to /output/entry.txt with plain readable permissions."""
    assert ENTRY.strip(), "entry must not be empty"
    assert ENTRY.endswith("\n"), "entry should end with a newline"
    # Cheap sanity check: the shipped program must still read and write files.
    assert "readFileSync" in ENTRY and "writeFileSync" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Only the file itself gets chmodded, never the /output directory.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
