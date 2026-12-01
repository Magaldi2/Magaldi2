#!/usr/bin/env python3
"""Generate olive-themed GitHub metric cards (stats, top languages, streak) as SVG.

Uses only the standard library. Reads GH_TOKEN and GH_USER from the environment.
With a personal token that can read private repositories, private repositories
and contributions are included; only aggregate numbers are rendered.

Usage:
  metrics.py --out DIR              query the GitHub GraphQL API
  metrics.py --out DIR --sample F   render from a saved JSON file instead
  metrics.py --out DIR --dump F     also save the collected data as JSON
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from html import escape

API = "https://api.github.com/graphql"

# Olive palette (matches the README)
BG, BORDER, TITLE, TEXT, MUTED, ACCENT, RING = (
    "#1B2110", "#556B2F", "#A9BA6B", "#E8E8D0", "#9AA27A", "#A9BA6B", "#8A9A5B")
LANG_COLORS = ["#A9BA6B", "#8A9A5B", "#C5D09A", "#6B7F3A", "#D8E0B5", "#556B2F", "#7A8C4A"]
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Sans-Serif"
TOP_LANGS = 6
# Left out of the languages card: notebooks store outputs (including images)
# inline, so their byte size dwarfs real source code.
HIDDEN_LANGS = {"Jupyter Notebook"}


# ---------------------------------------------------------------- data

def gql(token, query, variables):
    req = urllib.request.Request(
        API, data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-metrics"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
    if body.get("errors"):
        sys.exit(f"GraphQL error: {body['errors']}")
    return body["data"]


def query(token, as_viewer, body, variables=None, decls=()):
    """Run `body` under `viewer` (the token owner, which includes private data)
    or under `user(login: $login)`, and return that root object."""
    variables = dict(variables or {})
    decls = list(decls)
    if as_viewer:
        variables.pop("login", None)
        root = "viewer"
    else:
        decls.insert(0, "$login: String!")
        root = "user(login: $login)"
    head = f"query({', '.join(decls)})" if decls else "query"
    data = gql(token, f"{head} {{ {root} {{ {body} }} }}", variables)
    return data["viewer" if as_viewer else "user"]


def collect(token, login, as_viewer):
    v = {"login": login}
    profile = query(token, as_viewer, """
          name login createdAt
          pullRequests { totalCount }
          issues { totalCount }
          contributionsCollection {
            totalCommitContributions
            restrictedContributionsCount
            contributionCalendar { totalContributions }
          }""", v)

    langs, stars, repos, private, cursor = {}, 0, 0, 0, None
    while True:
        page = query(token, as_viewer, """
              repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, isFork: false) {
                pageInfo { hasNextPage endCursor }
                nodes {
                  stargazerCount
                  isPrivate
                  languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
                    edges { size node { name } }
                  }
                }
              }""", {**v, "cursor": cursor}, ["$cursor: String"])["repositories"]
        for repo in page["nodes"]:
            repos += 1
            private += repo["isPrivate"]
            stars += repo["stargazerCount"]
            for edge in repo["languages"]["edges"]:
                name = edge["node"]["name"]
                langs[name] = langs.get(name, 0) + edge["size"]
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]

    # Contribution calendar, one year per alias (the API caps a range at one year)
    today = dt.date.today()
    start_year = int(profile["createdAt"][:4])
    fields = []
    for year in range(start_year, today.year + 1):
        frm = f"{year}-01-01T00:00:00Z"
        to = f"{year}-12-31T23:59:59Z" if year < today.year else f"{today.isoformat()}T23:59:59Z"
        fields.append(f'y{year}: contributionsCollection(from: "{frm}", to: "{to}") '
                      '{ contributionCalendar { weeks { contributionDays { date contributionCount } } } }')
    cal = query(token, as_viewer, " ".join(fields), v)
    days = {}
    for block in cal.values():
        for week in block["contributionCalendar"]["weeks"]:
            for day in week["contributionDays"]:
                days[day["date"]] = day["contributionCount"]

    return {
        "name": profile["name"] or profile["login"],
        "login": profile["login"],
        # Private contributions are only reported as an aggregate count, so they
        # are added to the commits (as github-readme-stats does with count_private).
        "commits": profile["contributionsCollection"]["totalCommitContributions"]
                   + profile["contributionsCollection"]["restrictedContributionsCount"],
        "contributions_year": profile["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "prs": profile["pullRequests"]["totalCount"],
        "issues": profile["issues"]["totalCount"],
        "stars": stars,
        "repos": repos,
        "private_repos": private,
        "languages": langs,
        "days": days,
        "today": today.isoformat(),
    }


def streaks(days, today):
    """Return (total, current, current_range, longest, longest_range)."""
    dates = sorted(d for d in days if d <= today)
    total = sum(days[d] for d in dates)
    longest, best, run, run_start = 0, (None, None), 0, None
    for d in dates:
        if days[d] > 0:
            run_start = d if run == 0 else run_start
            run += 1
            if run > longest:
                longest, best = run, (run_start, d)
        else:
            run = 0
    # Current streak may end yesterday: today still counts as "in progress"
    current, cur_range = 0, (None, None)
    day = dt.date.fromisoformat(today)
    if days.get(today, 0) == 0:
        day -= dt.timedelta(days=1)
    end = day
    while days.get(day.isoformat(), 0) > 0:
        current += 1
        day -= dt.timedelta(days=1)
    if current:
        cur_range = ((day + dt.timedelta(days=1)).isoformat(), end.isoformat())
    return total, current, cur_range, longest, best


# ---------------------------------------------------------------- svg

def fmt(n):
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 10000 else f"{n:,}"


def short_date(iso, with_year=False):
    if not iso:
        return ""
    d = dt.date.fromisoformat(iso)
    return d.strftime("%b %-d, %Y" if with_year else "%b %-d")


def date_range(rng):
    a, b = rng
    if not a:
        return "—"
    same_year = a[:4] == b[:4]
    if a == b:
        return short_date(a, True)
    return f"{short_date(a, not same_year)} – {short_date(b, True)}"


def card(width, height, title, body):
    t = (f'<text x="25" y="35" fill="{TITLE}" font-size="18" font-weight="600">{escape(title)}</text>'
         if title else "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" font-family="{FONT}" role="img" aria-label="{escape(title or "GitHub streak")}">'
            f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" '
            f'fill="{BG}" stroke="{BORDER}"/>{t}{body}</svg>\n')


def ring(cx, cy, r, label_big, label_small):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RING}" stroke-width="6" opacity="0.35"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RING}" stroke-width="6" '
            f'stroke-dasharray="{2 * 3.1416 * r * 0.78:.1f} 999" stroke-linecap="round" '
            f'transform="rotate(-90 {cx} {cy})"/>'
            f'<text x="{cx}" y="{cy + 2}" text-anchor="middle" fill="{TEXT}" font-size="24" font-weight="700">{escape(label_big)}</text>'
            f'<text x="{cx}" y="{cy + 20}" text-anchor="middle" fill="{MUTED}" font-size="11">{escape(label_small)}</text>')


def stats_svg(d):
    rows = [("Commits (last year)", d["commits"]), ("Pull requests", d["prs"]),
            ("Issues", d["issues"]), ("Stars earned", d["stars"]),
            ("Repositories", d["repos"])]
    body = ""
    for i, (label, value) in enumerate(rows):
        y = 70 + i * 25
        body += (f'<circle cx="31" cy="{y - 4}" r="4" fill="{ACCENT}"/>'
                 f'<text x="45" y="{y}" fill="{TEXT}" font-size="14">{label}:</text>'
                 f'<text x="230" y="{y}" fill="{TEXT}" font-size="14" font-weight="700">{fmt(value)}</text>')
    body += ring(380, 105, 48, fmt(d["contributions_year"]), "last year")
    return card(467, 195, f"{d['name']}'s GitHub Stats", body)


def langs_svg(d):
    shown = {k: v for k, v in d["languages"].items() if k not in HIDDEN_LANGS}
    total = sum(shown.values()) or 1
    ranked = sorted(shown.items(), key=lambda kv: kv[1], reverse=True)
    top = ranked[:TOP_LANGS]
    rest = sum(v for _, v in ranked[TOP_LANGS:])
    if rest:
        top.append(("Other", rest))
    width, bar_w = 300, 250
    body, x = f'<clipPath id="bar"><rect x="25" y="52" width="{bar_w}" height="8" rx="4"/></clipPath><g clip-path="url(#bar)">', 25.0
    for i, (_, size) in enumerate(top):
        w = bar_w * size / total
        body += f'<rect x="{x:.2f}" y="52" width="{w + 0.5:.2f}" height="8" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
        x += w
    body += "</g>"
    for i, (name, size) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 25 + col * 130, 85 + row * 24
        body += (f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>'
                 f'<text x="{lx + 16}" y="{ly}" fill="{TEXT}" font-size="12">{escape(name)} '
                 f'<tspan fill="{MUTED}">{100 * size / total:.1f}%</tspan></text>')
    height = max(195, 85 + ((len(top) + 1) // 2) * 24)
    return card(width, height, "Most Used Languages", body)


def streak_svg(d):
    total, current, cur_rng, longest, long_rng = streaks(d["days"], d["today"])
    active = [day for day, n in d["days"].items() if n > 0]
    first = min(active) if active else d["today"]
    col = 495 / 3

    def stat(cx, big, label, sub):
        return (f'<text x="{cx}" y="90" text-anchor="middle" fill="{TEXT}" font-size="28" font-weight="700">{escape(big)}</text>'
                f'<text x="{cx}" y="148" text-anchor="middle" fill="{TITLE}" font-size="14" font-weight="700">{escape(label)}</text>'
                f'<text x="{cx}" y="168" text-anchor="middle" fill="{MUTED}" font-size="12">{escape(sub)}</text>')

    body = stat(col / 2, fmt(total), "Total Contributions", f"{short_date(first, True)} – Present")
    body += (f'<line x1="{col}" y1="35" x2="{col}" y2="160" stroke="{BORDER}"/>'
             f'<line x1="{2 * col}" y1="35" x2="{2 * col}" y2="160" stroke="{BORDER}"/>')
    cx = col * 1.5
    body += (f'<circle cx="{cx}" cy="80" r="40" fill="none" stroke="{RING}" stroke-width="5"/>'
             f'<text x="{cx}" y="90" text-anchor="middle" fill="{TEXT}" font-size="28" font-weight="700">{current}</text>'
             f'<text x="{cx}" y="148" text-anchor="middle" fill="{TITLE}" font-size="14" font-weight="700">Current Streak</text>'
             f'<text x="{cx}" y="168" text-anchor="middle" fill="{MUTED}" font-size="12">{escape(date_range(cur_rng))}</text>')
    body += stat(col * 2.5, str(longest), "Longest Streak", date_range(long_rng))
    return card(495, 195, "", body)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--sample", help="render from this JSON file instead of the API")
    ap.add_argument("--dump", help="save collected data to this JSON file")
    args = ap.parse_args()

    if args.sample:
        with open(args.sample) as f:
            data = json.load(f)
    else:
        token, login = os.environ.get("GH_TOKEN"), os.environ.get("GH_USER")
        if not token or not login:
            sys.exit("GH_TOKEN and GH_USER must be set")
        personal = os.environ.get("HAS_PRIVATE_TOKEN") == "true"
        # A personal token is queried as its owner (`viewer`), which is what
        # exposes private repositories and contributions.
        owner = gql(token, "query { viewer { login } }", {})["viewer"]["login"] if personal else None
        as_viewer = owner is not None and owner.lower() == login.lower()
        data = collect(token, login, as_viewer)
        data["status"] = {
            "token": "personal" if personal else "default",
            "token_owner_matches": as_viewer,
            "repos": data["repos"],
            "private_repos": data["private_repos"],
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        }
    if args.dump:
        with open(args.dump, "w") as f:
            json.dump(data, f)

    os.makedirs(args.out, exist_ok=True)
    for name, svg in [("stats.svg", stats_svg(data)), ("top-langs.svg", langs_svg(data)),
                      ("streak.svg", streak_svg(data))]:
        with open(os.path.join(args.out, name), "w") as f:
            f.write(svg)
    if "status" in data:
        # Non-sensitive diagnostics, published next to the cards
        with open(os.path.join(args.out, "status.json"), "w") as f:
            json.dump(data["status"], f, indent=2)

    total, current, _, longest, _ = streaks(data["days"], data["today"])
    if os.environ.get("HAS_PRIVATE_TOKEN") == "true" and not data.get("private_repos"):
        # GitHub Actions annotation: visible on the run page
        print("::warning::METRICS_TOKEN is set but no private repositories were found; "
              "check that the token has access to all repositories.")
    print(f"repos={data['repos']} private_repos={data.get('private_repos', 0)} languages={len(data['languages'])} stars={data['stars']} "
          f"commits_last_year={data['commits']} contributions_total={total} "
          f"current_streak={current} longest_streak={longest}")


if __name__ == "__main__":
    main()
