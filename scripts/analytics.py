#!/usr/bin/env python3
"""Pull the website's numbers into marketing/data/<date>-<days>d/ for the analytics-analyst agent.
Standard library only (plus the `openssl` command for Search Console's signed token).

    python3 scripts/analytics.py --days 7
    python3 scripts/analytics.py --days 28

Secrets come from marketing/.env (private repo, and git-ignored there too). Every source is optional:
without its keys it is skipped and the summary says so.

    UMAMI_API_KEY=...                      Umami Cloud › Settings › API keys
    UMAMI_WEBSITE_ID=...                   optional; defaults to site.json umami_website_id
    GSC_SERVICE_ACCOUNT_FILE=/Users/you/.config/pulsecanvas/gsc-service-account.json
    GSC_SITE=sc-domain:pulsecanvas.app     optional; defaults to sc-domain:<site.json host>
    BING_API_KEY=...                       Bing Webmaster Tools › Settings › API access
"""
import argparse
import base64
import datetime as dt
import json
import os
import subprocess
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "site.json").read_text())
HOST = SITE["base_url"].split("://", 1)[1]
OUT_ROOT = ROOT / "marketing" / "data"


def load_env():
    env = {}
    f = ROOT / "marketing" / ".env"
    if f.exists():
        for ln in f.read_text().splitlines():
            if "=" in ln and not ln.lstrip().startswith("#"):
                k, v = ln.split("=", 1)
                env[k.strip()] = v.strip().strip('"')
    env.update({k: v for k, v in os.environ.items() if k.startswith(("UMAMI_", "GSC_", "BING_"))})
    return env


def http(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode() or "null")


# ---------------------------------------------------------------- Umami Cloud
def umami(env, start, end):
    key = env.get("UMAMI_API_KEY")
    wid = env.get("UMAMI_WEBSITE_ID") or SITE.get("umami_website_id")
    if not key or not wid:
        return {"skipped": "no UMAMI_API_KEY or website id"}
    base = f"https://api.umami.is/v1/websites/{wid}"
    h = {"x-umami-api-key": key, "Accept": "application/json"}
    t0 = int(dt.datetime.combine(start, dt.time()).timestamp() * 1000)
    t1 = int(dt.datetime.combine(end, dt.time.max).timestamp() * 1000)
    q = f"startAt={t0}&endAt={t1}"
    out = {"range": [start.isoformat(), end.isoformat()]}

    def get(name, path):
        try:
            out[name] = http(f"{base}{path}", headers=h)
        except urllib.error.HTTPError as e:
            out[name] = {"error": e.code}
        time.sleep(0.4)   # Umami Cloud allows 50 calls per 15 s

    get("stats", f"/stats?{q}")
    get("pageviews_by_day", f"/pageviews?{q}&unit=day&timezone=UTC")
    for t in ("path", "referrer", "country", "device", "event"):
        get(f"top_{t}", f"/metrics?{q}&type={t}&limit=50")
    if isinstance(out.get("top_path"), dict):       # older API name for paths
        get("top_path", f"/metrics?{q}&type=url&limit=50")
    for ev, prop in (("App Store click", "placement"), ("Waitlist signup", "placement"),
                     ("Breathing timer started", "pattern")):
        get(f"event_{ev.lower().replace(' ', '_')}_{prop}",
            f"/event-data/values?{q}&eventName={urllib.parse.quote(ev)}&propertyName={prop}")
    return out


# ---------------------------------------------------------------- Google Search Console
def b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def gsc_token(sa):
    now = int(time.time())
    header = b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    claims = b64(json.dumps({"iss": sa["client_email"], "aud": "https://oauth2.googleapis.com/token",
                             "scope": "https://www.googleapis.com/auth/webmasters.readonly",
                             "iat": now, "exp": now + 3600}).encode())
    signing = f"{header}.{claims}".encode()
    with tempfile.NamedTemporaryFile("w", delete=False) as kf:
        kf.write(sa["private_key"])
        key_path = kf.name
    try:
        os.chmod(key_path, 0o600)
        sig = subprocess.run(["openssl", "dgst", "-sha256", "-sign", key_path], input=signing,
                             capture_output=True, check=True).stdout
    finally:
        os.unlink(key_path)
    jwt = f"{header}.{claims}.{b64(sig)}"
    body = urllib.parse.urlencode({"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
                                   "assertion": jwt}).encode()
    return http("https://oauth2.googleapis.com/token", data=body,
                headers={"Content-Type": "application/x-www-form-urlencoded"})["access_token"]


def gsc(env, start, end):
    f = env.get("GSC_SERVICE_ACCOUNT_FILE")
    if not f or not Path(os.path.expanduser(f)).exists():
        return {"skipped": "no GSC_SERVICE_ACCOUNT_FILE"}
    site = env.get("GSC_SITE") or f"sc-domain:{HOST}"
    try:
        token = gsc_token(json.loads(Path(os.path.expanduser(f)).read_text()))
    except Exception as e:  # noqa: BLE001 - report any auth problem as data, not a crash
        return {"error": f"auth failed: {e}"}
    url = ("https://www.googleapis.com/webmasters/v3/sites/"
           f"{urllib.parse.quote(site, safe='')}/searchAnalytics/query")
    h = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    out = {"site": site, "range": [start.isoformat(), end.isoformat()]}
    for name, dims in (("totals", []), ("by_query", ["query"]), ("by_page", ["page"]),
                       ("by_query_page", ["query", "page"]), ("by_date", ["date"]),
                       ("by_country", ["country"]), ("by_device", ["device"])):
        body = json.dumps({"startDate": start.isoformat(), "endDate": end.isoformat(),
                           "dimensions": dims, "rowLimit": 1000}).encode()
        try:
            out[name] = http(url, data=body, headers=h, method="POST").get("rows", [])
        except urllib.error.HTTPError as e:
            out[name] = {"error": e.code, "body": e.read().decode()[:300]}
    return out


# ---------------------------------------------------------------- Bing Webmaster Tools
def bing(env):
    key = env.get("BING_API_KEY")
    if not key:
        return {"skipped": "no BING_API_KEY"}
    site = urllib.parse.quote(SITE["base_url"] + "/", safe="")
    out = {}
    for name in ("GetQueryStats", "GetPageStats", "GetRankAndTrafficStats", "GetCrawlStats"):
        try:
            out[name] = http(f"https://ssl.bing.com/webmaster/api.svc/json/{name}?siteUrl={site}&apikey={key}",
                             headers={"Accept": "application/json"}).get("d")
        except urllib.error.HTTPError as e:
            out[name] = {"error": e.code}
    return out


# ---------------------------------------------------------------- summary
def status(src):
    """'skipped: …', the top-level error, the failed calls nested one level down, or 'ok'."""
    if src.get("skipped"):
        return src["skipped"]
    if src.get("error"):
        return f"error {src['error']}"
    failed = [f"{k} {v['error']}" for k, v in src.items() if isinstance(v, dict) and "error" in v]
    return f"failed: {', '.join(failed)}" if failed else "ok"


def summary(days, um, gs, bi):
    lines = [f"# Website numbers, last {days} days", ""]
    for name, src in (("Umami", um), ("Search Console", gs), ("Bing", bi)):
        if status(src) != "ok":
            lines.append(f"- {name}: {status(src)}")
    if "stats" in um and isinstance(um["stats"], dict):
        lines += ["", "## Umami", "", "```", json.dumps(um["stats"], indent=1)[:800], "```"]
        for k in ("top_path", "top_referrer", "top_event"):
            rows = um.get(k)
            if isinstance(rows, list):
                lines += ["", f"### {k[4:]}", ""] + [f"- {r.get('x')}: {r.get('y')}" for r in rows[:15]]
    if isinstance(gs.get("by_query_page"), list):
        rows = gs["by_query_page"]
        lines += ["", "## Search Console: striking distance (position 8–20, by impressions)", ""]
        sd = sorted([r for r in rows if 8 <= r["position"] <= 20], key=lambda r: -r["impressions"])[:20]
        lines += [f"- {r['keys'][0]} → {r['keys'][1]}: {r['impressions']} impr, pos {r['position']:.1f}" for r in sd]
        lines += ["", "## Search Console: low CTR on page one (≥ 100 impressions, CTR < 2%)", ""]
        lc = [r for r in gs.get("by_page", []) if r["impressions"] >= 100 and r["ctr"] < 0.02 and r["position"] <= 10]
        lines += [f"- {r['keys'][0]}: {r['impressions']} impr, CTR {r['ctr']:.1%}, pos {r['position']:.1f}" for r in lc]
        lines += ["", "## Search Console: top queries", ""]
        lines += [f"- {r['keys'][0]}: {r['clicks']} clicks, {r['impressions']} impr, pos {r['position']:.1f}"
                  for r in sorted(gs.get("by_query", []), key=lambda r: -r["impressions"])[:20]]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    env = load_env()
    today = dt.date.today()
    end = today - dt.timedelta(days=1)
    start = end - dt.timedelta(days=a.days - 1)
    gsc_end = today - dt.timedelta(days=3)                 # Search Console data lags 2–3 days
    gsc_start = gsc_end - dt.timedelta(days=a.days - 1)
    out = OUT_ROOT / f"{today.isoformat()}-{a.days}d"
    out.mkdir(parents=True, exist_ok=True)
    um, gs, bi = umami(env, start, end), gsc(env, gsc_start, gsc_end), bing(env)
    for name, data in (("umami", um), ("gsc", gs), ("bing", bi)):
        (out / f"{name}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    (out / "summary.md").write_text(summary(a.days, um, gs, bi))
    print(f"wrote {out}")
    for name, data in (("umami", um), ("gsc", gs), ("bing", bi)):
        print(f"  {name}: {status(data)}")


if __name__ == "__main__":
    main()
