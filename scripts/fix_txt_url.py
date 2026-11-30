#!/usr/bin/env python3
"""为 sources/*.txt 补写首行 URL（从同目录 README.md 的来源表解析）。
保守策略：只有当文件名域名能唯一匹配 README 中某条 URL 时才补写，否则跳过并记录。
"""
import os, re, glob

ROOT = '/workspace/gaokao-geography'
fixed, skipped = [], []

for txt in glob.glob(os.path.join(ROOT, 'papers', '**', 'sources', '*.txt'), recursive=True):
    d = os.path.dirname(txt)
    readme = os.path.join(os.path.dirname(d), 'README.md')
    with open(txt, 'r', encoding='utf-8', errors='ignore') as f:
        first = f.readline().strip()
    if re.match(r'^https?://', first):
        continue  # 已有 URL，跳过
    if not os.path.exists(readme):
        skipped.append((txt, '无README')); continue
    md = open(readme, encoding='utf-8', errors='ignore').read()
    # 解析表格行：| 域名 | ... | URL | ... |
    urls = re.findall(r'https?://[^\s|）)]+', md)
    if not urls:
        skipped.append((txt, 'README无URL')); continue
    # 文件名提取域名关键词
    base = os.path.basename(txt).replace('.txt', '')
    # 尝试把 base 中的域名与 URL 匹配（去掉 source- 前缀、常见后缀）
    keywords = [k for k in re.split(r'[-_.]', base) if k and k not in ('source','com','cn','www','org','net','mp','weixin','qq')]
    matched = []
    for u in set(urls):
        host = re.match(r'https?://([^/]+)', u).group(1)
        if base in host or host.replace('www.','') in base:
            matched.append(u)
    # 再用完整URL域名匹配
    if not matched:
        for u in set(urls):
            host = re.match(r'https?://([^/]+)', u).group(1)
            if any(k in host for k in keywords if len(k) >= 4):
                matched.append(u)
    matched = list(dict.fromkeys(matched))
    if len(matched) == 1:
        with open(txt, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        with open(txt, 'w', encoding='utf-8') as f:
            f.write(matched[0] + '\n' + content)
        fixed.append((os.path.relpath(txt, ROOT), matched[0][:60]))
    else:
        skipped.append((os.path.relpath(txt, ROOT), f'匹配{len(matched)}条URL'))

print(f'补写URL首行: {len(fixed)} 个')
for p, u in fixed[:15]:
    print('  OK', p, '->', u)
print(f'跳过: {len(skipped)} 个')
for p, why in skipped[:15]:
    print('  SKIP', p, why)
