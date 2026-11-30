import os, json, time, requests

token = os.environ["GH_TOKEN"]
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
s = requests.Session()

def get(url, tries=20):
    for i in range(tries):
        try:
            r = s.get(url, headers=headers, timeout=8)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (401, 403, 404):
                return {"__error__": r.status_code, "__body__": r.text[:300]}
        except Exception:
            pass
        time.sleep(0.6)
    return None

u = get("https://api.github.com/user")
print("USER:", json.dumps(u, ensure_ascii=False) if u is not None else "FAILED_ALL_RETRIES")

repos = get("https://api.github.com/user/repos?per_page=100&type=owner&sort=updated")
if isinstance(repos, list):
    print(f"REPO_COUNT: {len(repos)}")
    for rp in repos:
        print("REPO:", rp["full_name"], "|", rp.get("description"), "|", rp["updated_at"], "|private=", rp["private"])
else:
    print("REPOS:", json.dumps(repos, ensure_ascii=False) if repos is not None else "FAILED_ALL_RETRIES")
