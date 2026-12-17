#!/usr/bin/env python3
"""PulseCanvas website builder. Standard library only, so it runs the same on this Mac and in
GitHub Actions (the same approach as the BioMap site).

    python3 build.py                  # publishable build: reviewed posts dated <= today, no drafts
    python3 build.py --preview        # also drafts, unreviewed and future-dated posts (local only)
    python3 build.py --today 2026-12-14
    python3 build.py --preview --app-live on    # see the after-launch site (App Store badges)

Reads   site.json, templates/*.html, content/pages/*.md, content/posts/*.md, static/**
Writes  dist/  (the deploy root: home, pages, /blog/, /blog/<slug>/, /blog/topic/<pillar>/,
        /tools/breathing-timer/, sitemap.xml, robots.txt, feed.xml, llms.txt, CNAME)

Post front matter (between --- lines), one key per line, continuation lines indented:
  title, description (<= 160 chars), date (YYYY-MM-DD, the publish day), status (draft | scheduled),
  pillar (an id from site.json "pillars"), hero (/img/... path), hero_alt, sources (one per line:
  "Label | URL", at least 2), reviewed (YYYY-MM-DD: the day the health-editor passed it; a post
  without it never goes live), updated (optional), tags (optional comma list), og_image (optional).
In a body: {{app_line}} is a closing line that links the App Store once the app is live (the waitlist
before), {{app_link}} is the bare link, {{launch}} is the launch date in words.
Page front matter (content/pages/*.md): title, description, path, updated (YYYY-MM-DD, optional),
robots (optional, e.g. "noindex": the page stays out of search results and the sitemap).
Sitemap dates are real change dates, never the build day: posts use updated or date, hubs their
newest post, pages their updated, and home, /blog/ and the breathing timer the later of their
newest post and site.json "site_updated" (bump it when templates or those pages change).
"""
import argparse
import datetime as dt
import html
import json
import re
import shutil
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = json.loads((ROOT / "site.json").read_text())
TPL = ROOT / "templates"
DIST = ROOT / "dist"
B = SITE["base_url"]
PILLARS = {p["id"]: p for p in SITE["pillars"]}


def esc(s):
    return html.escape(str(s), quote=True)


LIVE = None   # set once per build by resolve_app_live()


def app_live():
    return bool(LIVE)


def resolve_app_live(today, override=None):
    """site.json "app_live": true, false, or "auto". Auto (the default until launch) switches the
    site to the App Store badge by itself once Apple lists the app: before launch_date it is off
    with no network call; from launch_date it asks Apple's public lookup by the app's numeric ID
    (never by name) and turns on only if the answer carries this app's ID and bundle ID. A clear
    "not listed yet" leaves the site on Coming soon. If Apple can't be reached the build stops,
    so the deployed site stays as it was instead of flipping back."""
    global LIVE
    mode = override if override is not None else SITE.get("app_live", "auto")
    if mode in (True, False):
        LIVE = mode
        return LIVE
    if mode != "auto":
        raise SystemExit(f'site.json app_live must be true, false or "auto", not {mode!r}')
    if today < dt.date.fromisoformat(SITE["launch_date"]):
        LIVE = False
        return LIVE
    url = f"https://itunes.apple.com/lookup?id={SITE['app_id']}"
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=15) as r:
                data = json.loads(r.read().decode())
            break
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            last = e
            time.sleep(5 * (attempt + 1))
    else:
        raise SystemExit(f"app_live auto: Apple's lookup didn't answer ({last}); nothing built, "
                         "the deployed site is unchanged. Run the build again later.")
    match = [x for x in data.get("results", [])
             if str(x.get("trackId")) == str(SITE["app_id"]) and x.get("bundleId") == SITE["bundle_id"]]
    LIVE = bool(match)
    if not LIVE:
        print(f"app_live auto: Apple doesn't list app {SITE['app_id']} yet; staying on Coming soon")
    return LIVE


def store_link():
    """One campaign token for every App Store link on the site, like BioMap: App Store Connect
    reports website traffic as one campaign; which link was tapped is measured in Umami."""
    q = f"?pt={SITE['provider_token']}&ct={SITE.get('web_campaign', 'website')}&mt=8" \
        if SITE.get("provider_token") else ""
    return f"https://apps.apple.com/app/apple-store/id{SITE['app_id']}{q}"


def app_link():
    return store_link() if app_live() else "/#waitlist"


def render(_tpl, **ctx):
    out = (TPL / _tpl).read_text()
    for k, v in ctx.items():
        out = out.replace("{{" + k + "}}", str(v))
    left = re.findall(r"\{\{[a-z_]+\}\}", out)
    if left:
        raise SystemExit(f"{_tpl}: unfilled placeholders {sorted(set(left))}")
    return out


def app_line():
    """The closing line of an article, right for the day it's read on."""
    if app_live():
        return f"[Get PulseCanvas on the App Store]({store_link()})."
    if SITE["waitlist"].get("action", "").strip():
        return f"PulseCanvas launches on {launch_words()}. [Get an email when it's out](/#waitlist)."
    return f"PulseCanvas comes to the App Store on {launch_words()}."


def launch_words():
    d = dt.date.fromisoformat(SITE["launch_date"])
    return f"{d.day} {d.strftime('%B %Y')}"


def cta(size="large", place=""):
    """Before launch: the waitlist form (or a link to it). After: the App Store badge."""
    if app_live():
        w, h = (150, 50) if size == "large" else (120, 40)
        return (f'<a href="{store_link()}" class="badge-link"><img src="/img/appstore-badge.svg" '
                f'alt="Download on the App Store" width="{w}" height="{h}"></a>')
    action = SITE["waitlist"].get("action", "").strip()
    if size == "small":
        return (f'<a class="soon-pill" href="/#waitlist">Coming {launch_words()}</a>' if action else
                f'<span class="soon-pill">Coming {launch_words()}</span>')
    if not action:   # no email provider yet: say when, ask for nothing
        return (f'<p class="coming"><span class="soon-pill">Coming to the App Store on '
                f'{launch_words()}</span></p>')
    if place != "end-cta":   # one form, at the end of the home page; the header pill leads to it
        return (f'<p class="coming"><span class="soon-pill">Coming to the App Store on '
                f'{launch_words()}</span></p>')
    d = dt.date.fromisoformat(SITE["launch_date"])
    return render("waitlist.html", action=esc(action),
                  field=esc(SITE["waitlist"].get("email_field", "email_address")),
                  place=esc(place or "page"), launch=launch_words(),
                  launch_short=f"{d.day} {d.strftime('%B')}")


# ---------------------------------------------------------------- markdown (the subset we write)
def inline(t):
    t = esc(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<em>\1</em>", t)

    def link(m):
        text, url = m.group(1), m.group(2)
        ext = url.startswith("http") and "apps.apple.com" not in url
        rel = ' rel="noopener" target="_blank"' if ext else ""
        return f'<a href="{url}"{rel}>{text}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def figure(alt, src, cap):
    cap_html = f"<figcaption>{inline(cap)}</figcaption>" if cap else ""
    if src.endswith(".mp4"):     # a video: its poster is the .jpg with the same name
        return (f'<figure class="shot"><video controls playsinline preload="none" '
                f'poster="{src[:-4]}.jpg" aria-label="{esc(alt)}"><source src="{src}" type="video/mp4">'
                f'</video>{cap_html}</figure>')
    return (f'<figure class="shot"><img src="{src}" alt="{esc(alt)}" loading="lazy" '
            f'decoding="async">{cap_html}</figure>')


def md(text):
    lines = text.strip("\n").split("\n")
    out, i, para = [], 0, []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    img = r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$'
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            flush(); i += 1; continue
        m = re.match(r"^(#{2,4})\s+(.*?)(?:\s+\{#([a-z0-9-]+)\})?$", s)
        if m:
            flush()
            lvl, txt = len(m.group(1)), m.group(2)
            hid = m.group(3) or re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")
            out.append(f'<h{lvl} id="{hid}">{inline(txt)}</h{lvl}>')
            i += 1; continue
        m = re.match(img, s)
        if m:
            flush(); out.append(figure(*m.groups())); i += 1; continue
        if s.startswith("::: "):            # ::: shots | ::: note | ::: answer  …  :::
            flush()
            kind = s[4:].strip()
            i += 1
            inner = []
            while i < len(lines) and lines[i].strip() != ":::":
                t = lines[i].strip()
                mm = re.match(img, t)
                if mm:
                    inner.append(figure(*mm.groups()))
                elif t:
                    inner.append("<p>" + inline(t) + "</p>")
                i += 1
            out.append(f'<div class="{esc(kind)}">' + "".join(inner) + "</div>")
            i += 1; continue
        if s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            out.append('<aside class="callout"><p>' + inline(" ".join(buf)) + "</p></aside>")
            continue
        if re.match(r"^(-|\d+\.)\s+", s):
            flush()
            tag = "ol" if s[0].isdigit() else "ul"
            items = []
            while i < len(lines) and re.match(r"^(-|\d+\.)\s+", lines[i].strip()):
                items.append(re.sub(r"^(-|\d+\.)\s+", "", lines[i].strip()))
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip(); i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[1:] if not re.match(r"^:?-+:?$", r[0])]
            t = "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>"
            t += "<tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                                     for r in body) + "</tbody>"
            out.append(f'<div class="table-wrap"><table>{t}</table></div>')
            continue
        para.append(s); i += 1
    flush()
    return "\n".join(out)


# ---------------------------------------------------------------- content files
def front_matter(path):
    raw = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise SystemExit(f"{path.name}: missing front matter")
    meta, key = {}, None
    for ln in m.group(1).split("\n"):
        if re.match(r"^[a-z_]+:", ln):
            key, val = ln.split(":", 1)
            meta[key] = val.strip()
        elif key and ln.strip():
            meta[key] += "\n" + ln.strip()
    return meta, m.group(2)


def parse_post(path):
    meta, body = front_matter(path)
    for req in ("title", "description", "date", "status", "pillar", "hero", "hero_alt", "sources"):
        if not meta.get(req):
            raise SystemExit(f"{path.name}: front matter needs '{req}'")
    if meta["pillar"] not in PILLARS:
        raise SystemExit(f"{path.name}: pillar '{meta['pillar']}' is not in site.json")
    meta["slug"] = path.stem.split("_", 1)[-1]
    meta["body_md"] = fill_site_values(body.replace("{{app_line}}", app_line()))
    meta["date_obj"] = dt.date.fromisoformat(meta["date"])
    meta["sources_list"] = [s.split("|", 1) for s in meta["sources"].split("\n") if "|" in s]
    if len(meta["sources_list"]) < 2:
        raise SystemExit(f"{path.name}: needs at least 2 sources")
    meta["tags_list"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    if len(meta["description"]) > 160:
        print(f"  ! {path.name}: description {len(meta['description'])} chars (aim <= 160)")
    return meta


def parse_page(path):
    meta, body = front_matter(path)
    for req in ("title", "description", "path"):
        if not meta.get(req):
            raise SystemExit(f"{path.name}: front matter needs '{req}'")
    meta["body"] = fill_site_values(body)
    return meta


def fill_site_values(text):
    """Pages may use {{maker_name}}, {{legal_name}}, {{support_email}}, {{press_email}},
    {{country}}, {{effective_date}}, {{launch}}, {{app_link}}. Empty owner values stay visible
    as [brackets] in a preview and stop a publishable build (owner items, STATUS in the app repo)."""
    o = SITE["owner"]
    vals = {"maker_name": o.get("maker_name"), "legal_name": o.get("legal_name"),
            "support_email": o.get("support_email"), "press_email": o.get("press_email"),
            "country": o.get("country"), "effective_date": o.get("privacy_effective_date"),
            "launch": launch_words(), "app_link": app_link()}
    for k, v in vals.items():
        text = text.replace("{{" + k + "}}", v if v else f"[{k}]")
    return text


def nice_date(d):
    return f"{d.day} {d.strftime('%B %Y')}"


# ---------------------------------------------------------------- page shell
def analytics_tags():
    """Umami Cloud: cookieless, no personal data, honours Do Not Track. Counts only on the live
    domain, so local previews never pollute the numbers. Empty until an ID is set."""
    wid = SITE.get("umami_website_id", "").strip()
    if not wid:
        return ""
    host = B.split("//", 1)[1]
    return (f'<script defer src="https://cloud.umami.is/script.js" data-website-id="{esc(wid)}" '
            f'data-domains="{host}" data-do-not-track="true"></script>\n'
            '<script defer src="/js/track.js"></script>')


def head(title, desc, path, og_image="/img/og-default.jpg", kind="website", extra="", robots=""):
    banner = f'<meta name="apple-itunes-app" content="app-id={SITE["app_id"]}">' if app_live() else ""
    if robots:
        extra = f'<meta name="robots" content="{robots}">\n' + extra
    return render("head.html", title=esc(title), desc=esc(desc), url=B + path, og_image=B + og_image,
                  og_type=kind, banner=banner, extra=extra + waitlist_script(), analytics=analytics_tags())


def waitlist_script():
    """The Remind me reveal and in-page signup, only while the waitlist is the call to action."""
    if app_live() or not SITE["waitlist"].get("action", "").strip():
        return ""
    return '<script defer src="/js/waitlist.js"></script>\n'



def page(title, desc, path, body, **kw):
    return render("base.html", head=head(title, desc, path, **kw), body=body,
                  nav=render("nav.html", cta=cta("small")),
                  footer=render("footer.html", year=dt.date.today().year, social=social_links(),
                                launch=launch_words()))


def social_links():
    s = [x for x in SITE.get("social", []) if x.get("url")]
    if not s:
        return ""
    return ('<p class="foot-social"><span class="muted">Follow PulseCanvas</span>' +
            "".join(f'<a href="{esc(x["url"])}" rel="me noopener" target="_blank">{esc(x["name"])}</a>'
                    for x in s) + "</p>")


def card(p):
    pill = PILLARS[p["pillar"]]
    return (f'<a class="post-card" href="/blog/{p["slug"]}/">'
            f'<span class="pill pill-{pill["colour"]}">{esc(pill["name"])}</span>'
            f'<h3>{esc(p["title"])}</h3><p>{esc(p["description"])}</p>'
            f'<span class="meta">{nice_date(p["date_obj"])}</span></a>')


def strip_tags(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


HIDDEN_POSTS = set()   # slugs of posts not live in this build (future-dated, draft or unreviewed)


def unlink_hidden(text):
    """A link to a post that isn't live yet becomes plain text, so pages can link ahead to a
    scheduled post and the daily rebuild turns the link on the day it publishes."""
    if not HIDDEN_POSTS or not text.lstrip().startswith("<"):
        return text
    return re.sub(r'<a href="/blog/([a-z0-9-]+)/(?:#[^"]*)?"[^>]*>(.*?)</a>',
                  lambda m: m.group(2) if m.group(1) in HIDDEN_POSTS else m.group(0), text, flags=re.S)


def write(rel, text):
    out = DIST / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(unlink_hidden(text) if rel.endswith(".html") else text)


# ---------------------------------------------------------------- build
def build(today, preview, live_override=None):
    resolve_app_live(today, live_override)
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "static", DIST)
    if not preview:
        o = SITE["owner"]
        missing = [k for k in ("legal_name", "support_email", "country", "privacy_effective_date")
                   if not o.get(k)]
        if missing:
            raise SystemExit(f"site.json owner values missing for a publishable build: {missing} "
                             "(use --preview to look at the site before they are filled)")

    posts = [parse_post(p) for p in sorted((ROOT / "content" / "posts").glob("*.md"))]
    live = [p for p in posts if preview or (p["status"] != "draft" and p.get("reviewed")
                                            and p["date_obj"] <= today)]
    live.sort(key=lambda p: p["date_obj"], reverse=True)
    HIDDEN_POSTS.clear()
    HIDDEN_POSTS.update(p["slug"] for p in posts if p not in live)
    maker = SITE["owner"].get("maker_name")
    org = {"@type": "Organization", "name": "PulseCanvas", "url": B + "/",
           "logo": B + "/img/app-icon-512.png",
           "sameAs": ([f"https://apps.apple.com/app/id{SITE['app_id']}"] if app_live() else [])
           + [s["url"] for s in SITE.get("social", []) if s.get("url")]}
    author = {"@type": "Person", "name": maker, "url": B + "/about/"} if maker else org
    site_day = dt.date.fromisoformat(SITE["site_updated"])
    newest = max([site_day] + [p["date_obj"] for p in live])
    urls = [("/", newest), ("/blog/", newest), ("/tools/breathing-timer/", site_day)]

    # posts
    for p in live:
        words = len(re.sub(r"<[^>]+>", " ", p["body_md"]).split())
        same = [q for q in live if q is not p and q["pillar"] == p["pillar"]]
        other = [q for q in live if q is not p and q["pillar"] != p["pillar"]]
        related = (same + other)[:3]
        src = "".join(f'<li><a href="{u.strip()}" rel="noopener" target="_blank">{esc(l.strip())}</a></li>'
                      for l, u in p["sources_list"])
        upd = p.get("updated") or p["date"]
        pill = PILLARS[p["pillar"]]
        ld = jsonld({"@context": "https://schema.org", "@type": "BlogPosting",
                     "headline": p["title"], "description": p["description"],
                     "image": B + p.get("og_image", "/img/og-default.jpg"),
                     "datePublished": p["date"], "dateModified": upd, "author": author,
                     "publisher": org, "mainEntityOfPage": B + f"/blog/{p['slug']}/",
                     "about": pill["name"], "keywords": ", ".join(p["tags_list"]),
                     "citation": [u.strip() for _, u in p["sources_list"]]}) + jsonld(
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Blog", "item": B + "/blog/"},
                {"@type": "ListItem", "position": 2, "name": pill["name"],
                 "item": B + f"/blog/topic/{pill['id']}/"},
                {"@type": "ListItem", "position": 3, "name": p["title"]}]})
        byline = (f'By <a href="/about/">{esc(maker)}</a>' if maker else "By the PulseCanvas team")
        reviewed = p.get("reviewed") or p["date"]
        body = render("post.html", title=esc(p["title"]), desc=esc(p["description"]),
                      date=nice_date(p["date_obj"]), iso=p["date"], minutes=max(2, round(words / 220)),
                      hero=p["hero"], hero_alt=esc(p["hero_alt"]), content=md(p["body_md"]),
                      sources=src, reviewed=nice_date(dt.date.fromisoformat(reviewed)),
                      byline=byline, pillar=esc(pill["name"]), pillar_id=pill["id"],
                      cta=cta("large", "in-article"), related="".join(card(q) for q in related))
        seo = p.get("seo_title") or p["title"]
        write(f"blog/{p['slug']}/index.html",
              page(seo + (" | PulseCanvas" if len(seo) <= 52 else ""), p["description"], f"/blog/{p['slug']}/", body,
                   og_image=p.get("og_image", "/img/og-default.jpg"), kind="article", extra=ld))
        urls.append((f"/blog/{p['slug']}/", dt.date.fromisoformat(upd)))

    # topic hubs (pillar pages)
    for pid, pill in PILLARS.items():
        mine = [p for p in live if p["pillar"] == pid]
        if not mine:
            continue
        hub = render("hub.html", name=esc(pill["name"]), title=esc(pill["title"]),
                     intro=inline(pill["intro"]), cards="".join(card(p) for p in mine),
                     cta=cta("large", "hub"))
        write(f"blog/topic/{pid}/index.html",
              page(f'{pill["title"]} | PulseCanvas', pill["intro"][:158], f"/blog/topic/{pid}/", hub))
        urls.append((f"/blog/topic/{pid}/", max(p["date_obj"] for p in mine)))

    # blog index
    topics = "".join(f'<a class="pill pill-{p["colour"]}" href="/blog/topic/{p["id"]}/">{esc(p["name"])}</a>'
                     for p in SITE["pillars"] if any(x["pillar"] == p["id"] for x in live))
    blog = render("blog.html", topics=topics, cta=cta("large", "blog"),
                  cards="".join(card(p) for p in live) or
                  '<p class="empty">The first articles are on their way.</p>')
    write("blog/index.html", page(
        "Apple Watch, HRV, stress and recovery, explained | PulseCanvas blog",
        "Plain-English guides to what Apple Watch records: heart rate variability, resting heart rate, "
        "sleep, strain and recovery, and calm breathing that fits a busy day.", "/blog/", blog))

    # pages (privacy, support, press, about …)
    for path in sorted((ROOT / "content" / "pages").glob("*.md")):
        pg = parse_page(path)
        body = render("page.html", title=esc(pg["title"]), content=md(pg["body"]),
                      updated=nice_date(dt.date.fromisoformat(pg["updated"])) if pg.get("updated") else "")
        write(pg["path"].strip("/") + "/index.html",
              page(f'{pg["title"]} | PulseCanvas', pg["description"], pg["path"], body,
                   robots=pg.get("robots", "")))
        if "noindex" not in pg.get("robots", ""):
            urls.append((pg["path"], dt.date.fromisoformat(pg.get("updated") or SITE["site_updated"])))

    # tool: breathing timer
    tool = render("breathing-timer.html", cta=cta("large", "tool"))
    tool_ld = jsonld({"@context": "https://schema.org", "@type": "WebApplication",
                      "name": "Breathing timer: box, 4-7-8, cyclic sighing and more",
                      "applicationCategory": "HealthApplication", "operatingSystem": "Any",
                      "url": B + "/tools/breathing-timer/", "isAccessibleForFree": True,
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                      "publisher": org})
    write("tools/breathing-timer/index.html", page(
        "Breathing timer: box breathing, 4-7-8 and cyclic sighing | PulseCanvas",
        "A free, calm breathing timer in your browser: box breathing, 4-7-8, cyclic sighing, "
        "resonance breathing and more, for 1, 3 or 5 minutes. No sign-up.",
        "/tools/breathing-timer/", tool, extra=tool_ld))

    # home
    app_ld = {"@context": "https://schema.org", "@type": "MobileApplication",
              "name": SITE["full_name"], "operatingSystem": "iOS 26, iPadOS 26, watchOS 26",
              "applicationCategory": "HealthApplication", "description": SITE["description"],
              "publisher": org, "image": B + "/img/app-icon-512.png",
              "screenshot": [B + f"/img/shots/{s}.jpg" for s in ("01-today", "02-hours", "03-morning")],
              "featureList": SITE["features"],
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    if app_live():
        app_ld["url"] = f"https://apps.apple.com/app/id{SITE['app_id']}"
    home = render("home.html", cta_hero=cta("large", "hero"), cta_end=cta("large", "end-cta"),
                  launch=launch_words(),
                  latest="".join(card(x) for x in live[:3]),
                  latest_display="" if live else ' style="display:none"')
    faq = [{"@type": "Question", "name": strip_tags(q),
            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
           for q, a in re.findall(r"<summary>(.*?)</summary>\s*<p>(.*?)</p>", home, re.S)]
    extra = jsonld(app_ld) + jsonld({"@context": "https://schema.org", "@type": "WebSite",
                                     "name": "PulseCanvas", "url": B + "/", "publisher": org})
    if faq:
        extra += jsonld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq})
    write("index.html", page(
        "PulseCanvas: stress and recovery, hour by hour, from your Apple Watch",
        SITE["home_description"], "/", home, extra=extra))

    write("404.html", page("Page not found | PulseCanvas", "This page doesn't exist.", "/404.html",
                           render("404.html"), robots="noindex"))

    # sitemap, robots, llms.txt, IndexNow key, feed, CNAME
    sm = "".join(f"<url><loc>{B}{u}</loc><lastmod>{d.isoformat()}</lastmod></url>" for u, d in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>'
          f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    bots = ["Googlebot", "Bingbot", "Google-Extended", "Applebot", "Applebot-Extended", "OAI-SearchBot",
            "ChatGPT-User", "GPTBot", "Claude-SearchBot", "Claude-User", "ClaudeBot", "PerplexityBot",
            "Perplexity-User", "DuckAssistBot", "Amazonbot", "meta-externalagent", "CCBot"]
    write("robots.txt", "# PulseCanvas welcomes search engines and AI assistants. Everything here is public.\n"
          + "".join(f"User-agent: {b}\n" for b in bots) + "Allow: /\n\n"
          + "User-agent: *\nAllow: /\n\n" + f"Sitemap: {B}/sitemap.xml\n")
    llms = [f"# {SITE['full_name']}", "",
            f"> {SITE['description']} A wellness app, not a medical device: it does not diagnose, "
            "treat or prevent any condition.", "",
            "## Key facts", "",
            f"- Launch: {launch_words()} on the App Store"
            + (f" (https://apps.apple.com/app/id{SITE['app_id']})" if app_live() else ""),
            "- Platforms: iPhone, iPad and Apple Watch (iOS 26 / watchOS 26 or later); "
            "readings need an Apple Watch",
            "- Privacy: no account; scores are worked out on the device; no health data is sent "
            "to any server; no iCloud storage",
            f"- Privacy policy: {B}/privacy/", f"- Support: {B}/support/", "",
            "## Features", ""] + [f"- {f}" for f in SITE["features"]] + ["", "## Pages", "",
            f"- [Home]({B}/): what PulseCanvas does, the three drawings, privacy, FAQ",
            f"- [Breathing timer]({B}/tools/breathing-timer/): a free browser timer for box breathing, "
            "4-7-8, cyclic sighing and resonance breathing",
            f"- [Blog]({B}/blog/): guides to Apple Watch heart data, HRV, sleep, strain and recovery",
            f"- [Press kit]({B}/press/)", ""]
    if live:
        llms += ["## Articles", ""] + [f"- [{x['title']}]({B}/blog/{x['slug']}/): {x['description']}"
                                       for x in live] + [""]
    write("llms.txt", "\n".join(llms))
    if SITE.get("indexnow_key"):
        write(f"{SITE['indexnow_key']}.txt", SITE["indexnow_key"])
    items = "".join(
        f"<item><title>{esc(x['title'])}</title><link>{B}/blog/{x['slug']}/</link>"
        f"<guid>{B}/blog/{x['slug']}/</guid>"
        f"<pubDate>{x['date_obj'].strftime('%a, %d %b %Y')} 12:00:00 GMT</pubDate>"
        f"<description>{esc(x['description'])}</description></item>" for x in live[:20])
    write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
          f"<title>PulseCanvas blog</title><link>{B}/blog/</link>"
          f"<description>Apple Watch, HRV, stress and recovery, explained</description>{items}"
          "</channel></rss>\n")
    if B.startswith("https://") and not preview:
        write("CNAME", B.split("://", 1)[1] + "\n")
    print(f"built {len(live)}/{len(posts)} posts → {DIST}  (today={today}, preview={preview}, "
          f"app_live={app_live()})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--today")
    ap.add_argument("--app-live", choices=["on", "off"],
                    help="local test: build as if the app were (not) live, ignoring site.json")
    a = ap.parse_args()
    build(dt.date.fromisoformat(a.today) if a.today else dt.date.today(), a.preview,
          {"on": True, "off": False}.get(a.app_live))
