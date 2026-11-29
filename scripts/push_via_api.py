#!/usr/bin/env python3
"""通过 GitHub Git Data API 精确提交本地变更（git push 走代理 502 时的可靠替代）。
用 git blob SHA 对比本地与远端，只上传真正新增/修改的文件。
用法: python3 push_via_api.py
"""
import os, sys, json, base64, time, subprocess, hashlib

REPO = 'MuqueX/gaokao-geography'
ROOT = '/workspace/gaokao-geography'
MSG = 'feat: 补全西部地区高考地理真题（28 份）'

def api(method, endpoint, payload=None, retries=10, raw_body=None):
    """调用 gh api，带 502 重试。"""
    args = ['gh', 'api']
    if method != 'GET':
        args += ['-X', method]
    args += [endpoint]
    if raw_body is not None:
        args += ['--input', '-']
    for i in range(retries):
        p = subprocess.run(args, input=raw_body, capture_output=True, text=True)
        try:
            return json.loads(p.stdout)
        except Exception:
            time.sleep(0.5 + i * 0.4)
    raise RuntimeError(f'API failed after {retries}: {method} {endpoint}\nSTDERR: {p.stderr}\nSTDOUT: {p.stdout[:200]}')

def git_blob_sha(data: bytes) -> str:
    h = hashlib.sha1()
    h.update(f'blob {len(data)}\0'.encode())
    h.update(data)
    return h.hexdigest()

# 1. 远端当前 main ref / commit / tree
ref = api('GET', f'repos/{REPO}/git/ref/heads/main')
base_commit = ref['object']['sha']
commit = api('GET', f'repos/{REPO}/git/commits/{base_commit}')
base_tree = commit['tree']['sha']
remote_tree = api('GET', f'repos/{REPO}/git/trees/{base_tree}?recursive=1')
remote = {t['path']: t['sha'] for t in remote_tree['tree'] if t['type'] == 'blob'}
print(f'远端文件数: {len(remote)}', flush=True)

# 2. 扫描本地所有文件，计算 blob SHA，与远端对比
changed = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d != '.git']
    for fn in filenames:
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
        with open(full, 'rb') as f:
            data = f.read()
        sha = git_blob_sha(data)
        if remote.get(rel) != sha:
            changed.append((rel, data, sha))

print(f'变更文件数: {len(changed)}', flush=True)
for rel, _, _ in changed[:40]:
    print('  CHANGE', rel, flush=True)

if not changed:
    print('无变更，无需提交'); sys.exit(0)

# 3. 上传变更文件为 blob
tree_entries = []
for idx, (rel, data, sha) in enumerate(changed):
    body = json.dumps({'content': base64.b64encode(data).decode(), 'encoding': 'base64'})
    blob = api('POST', f'repos/{REPO}/git/blobs', raw_body=body)
    tree_entries.append({'path': rel, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
    if (idx + 1) % 10 == 0:
        print(f'  已上传 {idx+1}/{len(changed)}', flush=True)

# 4. 创建新 tree（基于 base_tree，只改变更路径）
new_tree = api('POST', f'repos/{REPO}/git/trees',
               raw_body=json.dumps({'base_tree': base_tree, 'tree': tree_entries}))
# 5. 创建 commit
new_commit = api('POST', f'repos/{REPO}/git/commits',
                 raw_body=json.dumps({'message': MSG, 'tree': new_tree['sha'], 'parents': [base_commit]}))
# 6. 更新 ref
api('PATCH', f'repos/{REPO}/git/refs/heads/main',
    raw_body=json.dumps({'sha': new_commit['sha'], 'force': False}))
print(f'推送成功: {new_commit["sha"][:12]}  {len(changed)} 文件变更', flush=True)
