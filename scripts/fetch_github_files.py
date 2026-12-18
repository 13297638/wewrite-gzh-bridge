#!/usr/bin/env python3
"""Batch-download files from a GitHub repo via the contents API (base64).

Why this exists: in this environment `git clone`, raw.githubusercontent.com and
codeload (zip) time out or produce corrupt downloads through the proxy. The
api.github.com contents endpoint is reachable and returns file content as base64,
so this script is the reliable way to fetch skills/repos here.

Usage:
  python fetch_github_files.py OWNER REPO \
      --paths "SKILL.md,references/,scripts/" \
      --dest ~/.workbuddy/skills/<skill-name> \
      [--branch main] [--strip-prefix skills/] [--exclude "archive/,.github/"]

Notes:
  - Run with proxy removed for direct api.github.com access:
      env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy python ...
    Or, if direct fails, set a working proxy port explicitly.
  - --paths are comma-separated path prefixes (a trailing "/" means a directory).
  - --strip-prefix removes a leading path segment when writing to --dest.
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.request

API = "https://api.github.com"
HEADERS = {
    "User-Agent": "wewrite-gzh-bridge-fetcher",
    "Accept": "application/vnd.github+json",
}


def api_get(url, tries=4):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except Exception as exc:  # network here is flaky; retry
            last = exc
            if attempt < tries - 1:
                time.sleep(1 + attempt)
    raise last


def list_blobs(owner, repo, branch):
    url = f"{API}/repos/{owner}/{repo}/git/trees/{branch}?recursive=1"
    tree = api_get(url)["tree"]
    return [t["path"] for t in tree if t.get("type") == "blob"]


def matches(path, prefixes, excludes):
    if any(path.startswith(e) for e in excludes):
        return False
    if not prefixes:
        return True
    for p in prefixes:
        if path == p or (p.endswith("/") and path.startswith(p)):
            return True
    return False


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("owner")
    ap.add_argument("repo")
    ap.add_argument("--paths", default="", help="Comma-separated path prefixes to include")
    ap.add_argument("--dest", required=True, help="Destination directory")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--strip-prefix", default="", help="Leading path prefix to strip on write")
    ap.add_argument("--exclude", default="", help="Comma-separated path prefixes to exclude")
    args = ap.parse_args()

    prefixes = [p for p in args.paths.split(",") if p]
    excludes = [p for p in args.exclude.split(",") if p]
    dest_root = os.path.expanduser(args.dest)

    blobs = list_blobs(args.owner, args.repo, args.branch)
    selected = [p for p in blobs if matches(p, prefixes, excludes)]
    print(f"repo blobs: {len(blobs)} | selected: {len(selected)}")

    ok, fail = 0, []
    for remote_path in selected:
        url = f"{API}/repos/{args.owner}/{args.repo}/contents/{remote_path}?ref={args.branch}"
        local_rel = remote_path
        if args.strip_prefix and local_rel.startswith(args.strip_prefix):
            local_rel = local_rel[len(args.strip_prefix):]
        out = os.path.join(dest_root, local_rel)
        try:
            obj = api_get(url)
            content = base64.b64decode(obj["content"])
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as fh:
                fh.write(content)
            ok += 1
        except Exception as exc:
            fail.append((remote_path, str(exc)))

    print(f"downloaded: {ok} | failed: {len(fail)}")
    for path, err in fail:
        print(f"FAIL {path}: {err}", file=sys.stderr)
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
