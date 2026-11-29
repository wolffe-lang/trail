#!/usr/bin/env python3
"""Hold docs/GLYPHS.md to the rendered rich repertoire in both directions, and hold `trail --probe-glyphs`
(its code point list in src/game/game.lu) to the same list, so a glyph the rich tier draws is also measured."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
wanted={int(x,16) for x in re.findall(r'U\+([0-9A-F]{4,6})',(root/'docs/GLYPHS.md').read_text())}
seen=set()
for path in (root/'tests/goldens').rglob('*.txt'):
    if 'rich' in str(path):seen|={ord(c) for c in path.read_text() if ord(c)>127}
assert wanted==seen,('missing',seen-wanted,'stale',wanted-seen)
print(f'glyphs: {len(wanted)} documented non-ASCII rich glyphs, sets equal')
call=re.search(r'probe\.run\(\s*"trail",\s*\[([^\]]*)\]',(root/'src/game/game.lu').read_text())
assert call,'src/game/game.lu: no probe.run("trail", [...]) list'
probed=[int(x) for x in re.findall(r'\d+',call[1])]
assert len(probed)==len(set(probed)),('probed twice',sorted(c for c in set(probed) if probed.count(c)>1))
assert set(probed)==wanted,('not probed',['U+%04X'%c for c in sorted(wanted-set(probed))],
                            'probed, not documented',['U+%04X'%c for c in sorted(set(probed)-wanted)])
print(f'glyphs: --probe-glyphs measures the same {len(probed)} code points')
