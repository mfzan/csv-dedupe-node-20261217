# Writes the Node dedupe program as the entry text.
# First occurrence wins: header always kept, later duplicate rows dropped in order.
# Guarded for empty input; a single trailing empty line is ignored, CRLF rows compare whole.
import os

ENTRY = "import{readdirSync,readFileSync,writeFileSync}from'node:fs';\n// One pass, one hash per row: add() then compare size.\nconst id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);\nconst lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');\nif(lines.at(-1)==='')lines.pop();\nconst[header,...rows]=lines,seen=new Set(),out=header===undefined?[]:[header];\nfor(const row of rows){const n=seen.size;seen.add(row);if(seen.size>n)out.push(row)}\nwriteFileSync(`/output/${id}.out`,out.length?out.join('\\n')+'\\n':'');\n"

assert ENTRY.strip(), "entry must not be empty"
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
os.chmod('/output/entry.txt', 0o644)
