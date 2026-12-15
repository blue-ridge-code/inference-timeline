"""GitHub Issues tracker helper — REST only, via `gh api`.

Works in every surface this repo is used from:
  * Claude Code cloud sessions: `gh` is pre-authenticated through the session proxy, but
    GraphQL is blocked, so `gh issue ...` / `gh project ...` fail. REST via `gh api` works.
  * Local Claude Code / Codex / Copilot / Kimi on Paul's machine: `gh auth login` once.
Never use `gh issue` subcommands in this repo; use this script or `gh api` REST routes.

usage (run from the repo root):
  python scripts/tracker.py list [--label L] [--state open|closed|all]
  python scripts/tracker.py view N
  python scripts/tracker.py create "Title" --body-file F [--label L ...] [--parent N]
  python scripts/tracker.py comment N --body-file F | --body "text"
  python scripts/tracker.py close N --body-file F | --body "text"   (comment, then close)
  python scripts/tracker.py sub PARENT CHILD                         (add CHILD as sub-issue)
  python scripts/tracker.py block N BLOCKER                          (N is blocked by BLOCKER)
  python scripts/tracker.py frontier MAP                             (open, unblocked, unclaimed children)
  python scripts/tracker.py claim N --model M [--session HEX]        (claim comment, see model-roles.md)
  python scripts/tracker.py release N --model M --session HEX [--note TEXT]
  python scripts/tracker.py label NAME [--color HEX] [--desc TEXT]   (create if missing)
Set TRACKER_REPO=owner/repo to override the repo (default: git remote origin).
"""
import argparse, datetime, json, os, re, secrets, subprocess, sys, tempfile


def repo():
    if os.environ.get("TRACKER_REPO"):
        return os.environ["TRACKER_REPO"]
    url = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True, encoding="utf-8").stdout.strip()
    m = re.search(r"github\.com[:/]([^/]+/[^/.]+?)(?:\.git)?$", url)
    if not m:
        sys.exit("Cannot infer repo from origin; set TRACKER_REPO=owner/repo")
    return m.group(1)


def api(path, method="GET", payload=None, paginate=False):
    cmd = ["gh", "api", "-H", "Accept: application/vnd.github+json", "-H", "X-GitHub-Api-Version: 2022-11-28", "-X", method, path]
    if paginate:
        cmd.insert(2, "--paginate")
    tmp = None
    if payload is not None:
        tmp = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
        json.dump(payload, tmp)
        tmp.close()
        cmd += ["--input", tmp.name]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    finally:
        if tmp:
            os.unlink(tmp.name)
    if r.returncode != 0:
        sys.exit(f"gh api {method} {path} failed: {r.stderr.strip() or r.stdout.strip()}")
    out = r.stdout.strip()
    if not out:
        return None
    if paginate:  # --paginate concatenates JSON arrays
        out = "[" + re.sub(r"\]\s*\[", ",", out)[1:]
    return json.loads(out)


def body_arg(a):
    if getattr(a, "body_file", None):
        with open(a.body_file, encoding="utf-8") as f:
            return f.read()
    return a.body or ""


def issue(n):
    return api(f"repos/{R}/issues/{n}")


def children(n):
    return api(f"repos/{R}/issues/{n}/sub_issues?per_page=100", paginate=True) or []


def blockers(n):
    return api(f"repos/{R}/issues/{n}/dependencies/blocked_by?per_page=100", paginate=True) or []


def claimed(n):
    """True if the issue has a claim comment without a matching release (model-roles.md)."""
    live = set()
    for c in api(f"repos/{R}/issues/{n}/comments?per_page=100", paginate=True) or []:
        m = re.match(r"^(\S+) \(session ([0-9a-f]+)\) (started|released)", c["body"].strip())
        if m:
            key = (m.group(1), m.group(2))
            live.add(key) if m.group(3) == "started" else live.discard(key)
    return bool(live)


def line(i):
    labels = ",".join(l["name"] for l in i.get("labels", []))
    return f"#{i['number']}\t{i['state']}\t{i['title']}" + (f"\t[{labels}]" if labels else "")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("list"); x.add_argument("--label"); x.add_argument("--state", default="open")
    x = s.add_parser("view"); x.add_argument("n", type=int)
    x = s.add_parser("create"); x.add_argument("title"); x.add_argument("--body-file"); x.add_argument("--body"); x.add_argument("--label", action="append", default=[]); x.add_argument("--parent", type=int)
    for c in ("comment", "close"):
        x = s.add_parser(c); x.add_argument("n", type=int); x.add_argument("--body-file"); x.add_argument("--body")
    x = s.add_parser("sub"); x.add_argument("parent", type=int); x.add_argument("child", type=int)
    x = s.add_parser("block"); x.add_argument("n", type=int); x.add_argument("blocker", type=int)
    x = s.add_parser("frontier"); x.add_argument("map", type=int)
    x = s.add_parser("claim"); x.add_argument("n", type=int); x.add_argument("--model", required=True); x.add_argument("--session")
    x = s.add_parser("release"); x.add_argument("n", type=int); x.add_argument("--model", required=True); x.add_argument("--session", required=True); x.add_argument("--note", default="")
    x = s.add_parser("label"); x.add_argument("name"); x.add_argument("--color", default="1240e0"); x.add_argument("--desc", default="")
    a = p.parse_args()
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if a.cmd == "list":
        q = f"repos/{R}/issues?state={a.state}&per_page=100" + (f"&labels={a.label}" if a.label else "")
        for i in api(q, paginate=True) or []:
            if "pull_request" not in i:
                print(line(i))
    elif a.cmd == "view":
        i = issue(a.n)
        print(line(i)); print(i["html_url"]); print(); print(i.get("body") or "")
        for c in api(f"repos/{R}/issues/{a.n}/comments?per_page=100", paginate=True) or []:
            print(f"\n--- {c['user']['login']} {c['created_at']}\n{c['body']}")
    elif a.cmd == "create":
        i = api(f"repos/{R}/issues", "POST", {"title": a.title, "body": body_arg(a), "labels": a.label})
        if a.parent:
            api(f"repos/{R}/issues/{a.parent}/sub_issues", "POST", {"sub_issue_id": i["id"]})
        print(f"#{i['number']} {i['html_url']}")
    elif a.cmd == "comment":
        c = api(f"repos/{R}/issues/{a.n}/comments", "POST", {"body": body_arg(a)}); print(c["html_url"])
    elif a.cmd == "close":
        b = body_arg(a)
        if not b.strip():
            sys.exit("close needs a resolution comment (issue-tracker.md resolution checklist)")
        api(f"repos/{R}/issues/{a.n}/comments", "POST", {"body": b})
        api(f"repos/{R}/issues/{a.n}", "PATCH", {"state": "closed", "state_reason": "completed"}); print(f"closed #{a.n}")
    elif a.cmd == "sub":
        api(f"repos/{R}/issues/{a.parent}/sub_issues", "POST", {"sub_issue_id": issue(a.child)["id"]}); print(f"#{a.child} is a sub-issue of #{a.parent}")
    elif a.cmd == "block":
        api(f"repos/{R}/issues/{a.n}/dependencies/blocked_by", "POST", {"issue_id": issue(a.blocker)["id"]}); print(f"#{a.n} blocked by #{a.blocker}")
    elif a.cmd == "frontier":
        for c in children(a.map):
            if c["state"] != "open":
                continue
            if any(b["state"] == "open" for b in blockers(c["number"])) or claimed(c["number"]):
                continue
            print(line(c))
    elif a.cmd == "claim":
        if claimed(a.n):
            sys.exit(f"#{a.n} has an unreleased claim; surface it to the user instead of working around it")
        sess = a.session or secrets.token_hex(4)
        api(f"repos/{R}/issues/{a.n}/comments", "POST", {"body": f"{a.model} (session {sess}) started {now}"}); print(sess)
    elif a.cmd == "release":
        api(f"repos/{R}/issues/{a.n}/comments", "POST", {"body": f"{a.model} (session {a.session}) released {now}" + (f" — {a.note}" if a.note else "")}); print("released")
    elif a.cmd == "label":
        have = {l["name"] for l in api(f"repos/{R}/labels?per_page=100", paginate=True) or []}
        if a.name in have:
            print(f"label {a.name} exists")
        else:
            api(f"repos/{R}/labels", "POST", {"name": a.name, "color": a.color, "description": a.desc}); print(f"created label {a.name}")


R = repo()
if __name__ == "__main__":
    main()
