import re
from pathlib import Path

ROOT = Path('/workspace/gaokao-geography')

# 合并 SOURCES.md 冲突：双方行都保留（去重）
sources_files = [
    'papers/2024/山东卷/sources/SOURCES.md',
    'papers/2025/山东卷/sources/SOURCES.md',
    'papers/2025/浙江卷（6月）/sources/SOURCES.md',
]
marker = '<' * 7
sep = '=' * 7
endmark = '>' * 7
pattern = re.compile(re.escape(marker) + r' HEAD\n(.*?)\n' + re.escape(sep) + r'\n(.*?)\n' + re.escape(endmark) + r'[^\n]*', re.S)

for f in sources_files:
    p = ROOT / f
    t = p.read_text(encoding='utf-8')
    def merge(m):
        a, b = m.group(1).strip(), m.group(2).strip()
        seen, out = set(), []
        for line in (a, b):
            for sub in line.split('\n'):
                s = sub.strip()
                if s and not s.startswith('| ---') and s not in seen:
                    seen.add(s)
                    out.append(s)
        return '\n'.join(out)
    t2 = pattern.sub(merge, t)
    p.write_text(t2, encoding='utf-8')
    print(f'{f}: 冲突清除={marker not in t2}')

# sjds.net.txt：取更长的版本
f = 'papers/2025/山东卷/sources/sjds.net.txt'
p = ROOT / f
t = p.read_text(encoding='utf-8')
m = pattern.search(t)
if m:
    a, b = m.group(1), m.group(2)
    chosen = a if len(a) >= len(b) else b
    p.write_text(t[:m.start()] + chosen + t[m.end():], encoding='utf-8')
    print(f'{f}: 采用更长版本({len(chosen)}字符)')
