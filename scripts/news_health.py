#!/usr/bin/env python3
"""新聞排程健康檢查（2026-12-03 起，news-monitor.yml 最後一步、不論前面成敗都跑）。

用戶 2026-12-03 決定：每個 repo 固定一個 issue（label news-health）追蹤新聞排程異常，反覆發生看得出來。
- 異常：本次有步驟失敗（GitHub API 查本 run 各步驟結論）；或某個新聞來源連續 STREAK 次排程收 0 則、或本次沒更新到
  （來源＝data/news/*.json 裡有 fetched_at 的檔，例如 google_rss.json、google_search.json、<國>_news.json；
  google_search.json 全部查詢失敗也算 0 則）。單次 0 則可能是正常的（剛好沒有新聞），所以要連續。
- 發生異常：issue 關著就重開並留言（列出異常與本次各來源筆數）；已開著、異常內容變了才再留言，同樣的異常不每小時重複留言。
- 恢復正常：留言「已恢復」並關閉。issue 不刪、不另開，歷次重開與留言就是反覆發生的紀錄。
- 各來源連續 0 則的次數存在 issue 內文的隱藏註解（不寫進 repo），沒有 issue 時第一次執行建立（正常就建立後關閉）。
- 只用標準函式庫（不依賴 setup-python 那步成功）。讀不到 GitHub API 就印 ✗ 並 exit 1（這一步會顯示失敗）。

環境變數：GH_TOKEN／GITHUB_TOKEN、GITHUB_REPOSITORY、GITHUB_RUN_ID、GITHUB_SERVER_URL、JOB_STATUS（${{ job.status }}）、
NEWS_RUN_STARTED（第一步寫入的開始時間，ISO 8601）。`--dry-run` 只印出判斷，不呼叫寫入 API。
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEWS = ROOT / "data" / "news"
LABEL = "news-health"
TITLE = "新聞排程異常追蹤（自動）"
STREAK = 3          # 同一來源連續幾次 0 則或沒更新才算異常
SKIP = {"keywords.json", "matched_news.json", "synonyms.json", "synonyms_auto.json"}
STATE_RE = re.compile(r"<!-- news-health-state (\{.*?\}) -->", re.S)
LIST_KEYS = ("news", "articles", "items")


def parse_time(s: str | None) -> datetime | None:
    if not s or not isinstance(s, str):
        return None
    try:
        t = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)   # 沒有時區的是 runner 時間（UTC）


def source_counts(started: datetime | None) -> dict[str, int | None]:
    """本次排程更新到的來源 → 筆數；這次沒更新的來源值為 None。筆數看不出來的檔（沒有 count、也沒有清單）不算來源。"""
    out: dict[str, int | None] = {}
    for f in sorted(NEWS.glob("*.json")):
        if f.name in SKIP:
            continue
        try:
            j = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            out[f.stem] = None
            continue
        if not isinstance(j, dict) or "fetched_at" not in j:
            continue
        lists = [j[k] for k in LIST_KEYS if isinstance(j.get(k), list)]
        for k in LIST_KEYS:   # Ca／Hk／Sg：{"articles": {"all": [...], "relevant": [...]}}
            v = j.get(k)
            if isinstance(v, dict) and isinstance(v.get("all"), list):
                lists.append(v["all"])
        if isinstance(j.get("count"), int):
            n = j["count"]
        elif lists:
            n = len(lists[0])
        else:
            continue
        if f.stem == "google_search" and j.get("queries") and j.get("failed", 0) >= len(j["queries"]):
            n = 0
        t = parse_time(j.get("fetched_at"))
        fresh = started is None or (t is not None and t >= started - timedelta(minutes=2))
        out[f.stem] = n if fresh else None
    return out


class GitHub:
    def __init__(self, repo: str, token: str, dry: bool = False):
        self.base = f"https://api.github.com/repos/{repo}"
        self.token, self.dry = token, dry

    def call(self, method: str, path: str, body: dict | None = None):
        if self.dry and method != "GET":
            print(f"  (dry-run) {method} {path} {json.dumps(body, ensure_ascii=False)[:300] if body else ''}")
            return {"number": 0, "state": "closed", "body": ""}
        req = urllib.request.Request(self.base + path, method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Authorization": f"Bearer {self.token}",
                                              "Accept": "application/vnd.github+json",
                                              "X-GitHub-Api-Version": "2022-11-28"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
        return json.loads(data) if data else None


def failed_steps(gh: GitHub, run_id: str) -> list[str]:
    jobs = gh.call("GET", f"/actions/runs/{run_id}/jobs?per_page=100") or {}
    return [f"{j.get('name')} / {s.get('name')}" for j in jobs.get("jobs", [])
            for s in j.get("steps", []) if s.get("conclusion") == "failure"]


def find_issue(gh: GitHub):
    found = gh.call("GET", f"/issues?labels={LABEL}&state=all&per_page=100&sort=created&direction=asc") or []
    found = [i for i in found if "pull_request" not in i]
    return found[0] if found else None


def evaluate(prev: dict, counts: dict[str, int | None], steps: list[str], job_status: str) -> tuple[dict, list[str]]:
    """回傳（新狀態, 異常清單）。prev["zero"]：來源 → 連續 0 則／沒更新的次數。"""
    # 來源檔已從 repo 移除（換掉的來源，例 2026-12-03 Tw 的 tzuchi_chiayi）就不再追蹤
    zero = {k: v for k, v in prev.get("zero", {}).items() if (NEWS / f"{k}.json").exists()}
    for src in set(zero) | set(counts):
        n = counts.get(src)
        if n is None and src not in zero:
            continue        # 從沒在監測期間更新過的舊檔（已停用的來源），不追蹤
        zero[src] = zero.get(src, 0) + 1 if not n else 0
    problems = [f"步驟失敗：{s}" for s in steps]
    if job_status and job_status != "success" and not steps:
        problems.append(f"排程結果 {job_status}（查不到是哪一步）")
    for src, k in sorted(zero.items()):
        if k >= STREAK:
            what = "沒更新" if counts.get(src) is None else "0 則"
            problems.append(f"來源 {src}：連續 {k} 次排程收 0 則或沒更新（本次{what}）")
    return {"zero": zero}, problems


def signature(problems: list[str]) -> str:
    return "\n".join(re.sub(r"連續 \d+ 次", "連續", p) for p in problems)


def render_body(state: dict, problems: list[str], counts: dict, run_url: str, now: str) -> str:
    lines = [
        "這個 issue 由新聞排程（`.github/workflows/news-monitor.yml` 最後一步 `scripts/news_health.py`）自動維護，"
        "每個 repo 只有這一個：發生異常時重開並留言，恢復正常時留言並關閉。歷次重開與留言就是反覆發生的紀錄。",
        "",
        f"異常的判定：本次有步驟失敗；或某個新聞來源連續 {STREAK} 次排程收 0 則或沒更新（單次 0 則可能是剛好沒有新聞，不算）。",
        "",
        f"最近一次檢查：{now}（[run]({run_url})）　狀態：{'異常' if problems else '正常'}",
        "",
        "| 來源 | 本次筆數 | 連續 0 則／沒更新次數 |",
        "|------|---------|----------------------|",
    ]
    for src in sorted(state["zero"]):
        n = counts.get(src)
        lines.append(f"| {src} | {'沒更新' if n is None else n} | {state['zero'].get(src, 0)} |")
    if problems:
        lines += ["", "目前的異常：", *[f"- {p}" for p in problems]]
    lines += ["", f"<!-- news-health-state {json.dumps({**state, 'sig': signature(problems)}, ensure_ascii=False)} -->"]
    return "\n".join(lines)


def comment_text(problems: list[str], counts: dict, run_url: str, reopened: bool) -> str:
    head = "新聞排程發生異常（重新開啟）" if reopened else "新聞排程異常內容有變"
    src = "、".join(f"{k} {'沒更新' if v is None else v}" for k, v in sorted(counts.items())) or "（沒有來源檔）"
    return "\n".join([f"**{head}**　[run]({run_url})", "", *[f"- {p}" for p in problems], "", f"本次各來源筆數：{src}"])


def main() -> int:
    dry = "--dry-run" in sys.argv
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    run_url = f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/{repo}/actions/runs/{run_id}"
    started = parse_time(os.environ.get("NEWS_RUN_STARTED"))
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    if not repo or not token:
        print("✗ 缺 GITHUB_REPOSITORY 或 GH_TOKEN，無法檢查")
        return 1
    gh = GitHub(repo, token, dry)
    try:
        steps = failed_steps(gh, run_id) if run_id else []
        issue = find_issue(gh)
        m = STATE_RE.search((issue or {}).get("body") or "")
        prev = json.loads(m.group(1)) if m else {}
        counts = source_counts(started)
        state, problems = evaluate(prev, counts, steps, os.environ.get("JOB_STATUS", ""))
        counts = {k: counts.get(k) for k in sorted(state["zero"])}   # 只列追蹤中的來源
        body = render_body(state, problems, counts, run_url, now)
        print(f"新聞排程檢查：{'異常 ' + str(len(problems)) + ' 項' if problems else '正常'}；來源 {counts}")
        for p in problems:
            print(f"  ✗ {p}")
        if issue is None:
            try:
                gh.call("POST", "/labels", {"name": LABEL, "color": "d93f0b", "description": "新聞排程異常追蹤（自動）"})
            except urllib.error.HTTPError as e:
                if e.code != 422:   # 422＝label 已存在
                    raise
            issue = gh.call("POST", "/issues", {"title": TITLE, "body": body, "labels": [LABEL]})
            if problems:
                gh.call("POST", f"/issues/{issue['number']}/comments", {"body": comment_text(problems, counts, run_url, False)})
            else:
                gh.call("PATCH", f"/issues/{issue['number']}", {"state": "closed", "state_reason": "completed"})
            return 0
        num, is_open = issue["number"], issue.get("state") == "open"
        if problems:
            if not is_open:
                gh.call("POST", f"/issues/{num}/comments", {"body": comment_text(problems, counts, run_url, True)})
                gh.call("PATCH", f"/issues/{num}", {"body": body, "state": "open"})
                return 0
            if signature(problems) != prev.get("sig"):
                gh.call("POST", f"/issues/{num}/comments", {"body": comment_text(problems, counts, run_url, False)})
        elif is_open:
            gh.call("POST", f"/issues/{num}/comments", {"body": f"**已恢復正常**　[run]({run_url})，關閉。"})
            gh.call("PATCH", f"/issues/{num}", {"body": body, "state": "closed", "state_reason": "completed"})
            return 0
        gh.call("PATCH", f"/issues/{num}", {"body": body})
    except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
        print(f"✗ 新聞排程檢查無法完成：{e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
