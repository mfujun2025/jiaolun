# -*- coding: utf-8 -*-
"""GitHub Git Data API 备用推送通道（git push 502 时使用）。
把本地 commit 相对远程 HEAD 的文件变更，通过 API 创建 blob/tree/commit 并更新 ref。
token 从 C:/Users/Huawei/.git-credentials 读取。
"""
import re, json, base64, urllib.request, urllib.error, subprocess, sys

OWNER, REPO, BRANCH = 'mfujun2025', 'jiaolun', 'gh-pages'
API = 'https://api.github.com'
CRED = 'C:/Users/Huawei/.git-credentials'

def token():
    s = open(CRED, encoding='utf-8').read().strip()
    return re.match(r'https://[^:]+:([^@]+)@', s).group(1)

TOK = token()

def api(path, method='GET', data=None):
    url = API + path
    headers = {'Authorization': 'Bearer ' + TOK, 'User-Agent': 'jiaolun-deploy',
               'Accept': 'application/vnd.github+json'}
    body = None
    if data is not None:
        body = json.dumps(data).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        err = e.read().decode('utf-8', 'ignore')
        raise RuntimeError(f'{method} {path} HTTP {e.code}: {err[:300]}')

# 1. 远程 HEAD
remote = api(f'/repos/{OWNER}/{REPO}/branches/{BRANCH}')
remote_sha = remote['commit']['sha']
print('远程 HEAD:', remote_sha[:12])

# 2. 本地相对远程的文件变更（用 git diff --name-status）
def git(*args):
    return subprocess.check_output(['git'] + list(args), cwd='.', text=True, encoding='utf-8').strip()

# 找到本地与远程的共同基点：远程 sha 对应的本地 commit 一定存在（上次 push 的）
changed = git('diff', '--name-status', remote_sha, 'HEAD').split('\n')
changed = [l for l in changed if l.strip()]
print('变更文件数:', len(changed))

files = []
for line in changed:
    parts = line.split('\t')
    status, path = parts[0], parts[-1]
    if status.startswith('D'):
        files.append((path, None))
    else:
        content = open(path, encoding='utf-8').read()
        files.append((path, content))
for p, c in files:
    print(f'  {p}: {"DELETE" if c is None else str(len(c)) + " chars"}')

# 3. 创建 blobs
tree_items = []
for path, content in files:
    if content is None:
        tree_items.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': None})
    else:
        r = api(f'/repos/{OWNER}/{REPO}/git/blobs', 'POST',
                {'content': content, 'encoding': 'utf-8'})
        tree_items.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': r['sha']})

# 4. 创建 tree（base_tree = 远程 commit 的 tree）
remote_commit = api(f'/repos/{OWNER}/{REPO}/git/commits/{remote_sha}')
base_tree = remote_commit['tree']['sha']
tree = api(f'/repos/{OWNER}/{REPO}/git/trees', 'POST',
           {'base_tree': base_tree, 'tree': tree_items})
print('新 tree:', tree['sha'][:12])

# 5. 创建 commit
msg = 'Add Pillar D quality & purchase guide 2026: buyer-perspective closure, standards white-list, Schema Article+Breadcrumb+FAQ, four-Pillar bidirectional links (via API)'
commit = api(f'/repos/{OWNER}/{REPO}/git/commits', 'POST',
             {'message': msg, 'tree': tree['sha'], 'parents': [remote_sha]})
print('新 commit:', commit['sha'][:12])

# 6. 更新 ref
ref = api(f'/repos/{OWNER}/{REPO}/git/refs/heads/{BRANCH}', 'PATCH',
          {'sha': commit['sha'], 'force': False})
print('ref 已更新:', ref['object']['sha'][:12])
print('✅ 推送完成')
