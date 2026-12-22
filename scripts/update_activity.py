"""Gera os cards de atividade (mapa de contribuições, totais e linguagens).

Precisa das variáveis GITHUB_TOKEN e PROFILE_LOGIN. Roda pelo workflow
.github/workflows/update-activity.yml, mas também funciona localmente:
GITHUB_TOKEN=$(gh auth token) PROFILE_LOGIN=JoaoVitorMS0 python3 scripts/update_activity.py
"""
import json
import os
import urllib.request
from datetime import date

from theme import REDUCED, THEMES, svg, text, write

LOGIN = os.environ["PROFILE_LOGIN"]
TOKEN = os.environ["GITHUB_TOKEN"]
MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


def graphql(query, variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Content-Type": "application/json",
            "User-Agent": "profile-activity",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


MAIN_QUERY = """query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection {
      contributionYears
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}"""


def fmt(number):
    return f"{number:,}".replace(",", ".")


def collect():
    user = graphql(MAIN_QUERY, {"login": LOGIN})
    collection = user["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    years = sorted(collection["contributionYears"])

    aliases = "\n".join(
        f'y{y}: contributionsCollection(from: "{y}-01-01T00:00:00Z", to: "{y}-12-31T23:59:59Z") '
        "{ contributionCalendar { totalContributions } }"
        for y in years
    )
    per_year = graphql(f"query($login: String!) {{ user(login: $login) {{ {aliases} }} }}", {"login": LOGIN})
    all_time = sum(v["contributionCalendar"]["totalContributions"] for v in per_year.values())

    days = [d for w in calendar["weeks"] for d in w["contributionDays"]]
    active = sum(1 for d in days if d["contributionCount"] > 0)
    streak = best = 0
    for d in days:
        streak = streak + 1 if d["contributionCount"] > 0 else 0
        best = max(best, streak)

    sizes = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            sizes[edge["node"]["name"]] = sizes.get(edge["node"]["name"], 0) + edge["size"]
    total_size = sum(sizes.values()) or 1
    languages = sorted(sizes.items(), key=lambda item: -item[1])[:5]

    return {
        "weeks": calendar["weeks"],
        "year_total": calendar["totalContributions"],
        "all_time": all_time,
        "first_year": years[0] if years else date.today().year,
        "active": active,
        "streak": best,
        "repos": user["repositories"]["totalCount"],
        "languages": [(name, size / total_size) for name, size in languages],
    }


def heatmap(t, data):
    weeks = data["weeks"]
    peak = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=0)
    cells, months, last_month = [], [], None
    for i, week in enumerate(weeks):
        first = date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7 and i < len(weeks) - 2:
            months.append(text(18 + i * 15, 66, MONTHS[first.month - 1], 11, 400, t["faint"]))
            last_month = first.month
        for d in week["contributionDays"]:
            n = d["contributionCount"]
            level = 0 if n == 0 else min(4, 1 + (3 * n) // max(1, peak))
            row = (date.fromisoformat(d["date"]).weekday() + 1) % 7
            cells.append(
                f'<rect style="animation-delay:{i * 0.018:.3f}s" x="{18 + i * 15}" y="{76 + row * 15}" '
                f'width="12" height="12" rx="2.5" fill="{t["heat"][level]}"><title>{d["date"]}: {n}</title></rect>'
            )
    legend = "".join(
        f'<rect x="{706 + i * 15}" y="196" width="12" height="12" rx="2.5" fill="{c}"/>' for i, c in enumerate(t["heat"])
    )
    body = f"""<style>{REDUCED} {{.cells rect{{animation:pop .5s cubic-bezier(.2,.8,.3,1) both}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(4px)}}100%{{opacity:1;transform:none}}}}</style>
<rect x="0.5" y="0.5" width="827" height="219" rx="10" fill="none" stroke="{t['border']}"/>
{text(18, 36, "Contribuições nos últimos 12 meses", 16, 600, t['text'])}
{text(810, 36, fmt(data['year_total']), 16, 600, t['red_text'], "end")}
{''.join(months)}
<g class="cells">{''.join(cells)}</g>
{text(698, 206, "Menos", 11, 400, t['faint'], "end")}{legend}{text(784, 206, "Mais", 11, 400, t['faint'])}"""
    return svg(828, 226, "Mapa de contribuições do GitHub nos últimos 12 meses", body)


def totals(t, data):
    rows = [
        ("Contribuições, últimos 12 meses", fmt(data["year_total"])),
        (f"Contribuições desde {data['first_year']}", fmt(data["all_time"])),
        ("Dias ativos, últimos 12 meses", fmt(data["active"])),
        ("Maior sequência, últimos 12 meses", f"{data['streak']} dias" if data["streak"] != 1 else "1 dia"),
        ("Repositórios públicos", fmt(data["repos"])),
    ]
    body = [
        f'<rect x="0.5" y="0.5" width="411" height="231" rx="10" fill="none" stroke="{t["border"]}"/>',
        text(24, 40, "Totais", 16, 600, t["text"]),
    ]
    for i, (label, value) in enumerate(rows):
        y = 76 + i * 32
        body.append(text(24, y, label, 15, 400, t["muted"]))
        body.append(text(388, y, value, 15, 600, t["text"], "end"))
    title = "Totais. " + ". ".join(f"{label}: {value}" for label, value in rows)
    return svg(412, 238, title, "\n".join(body))


def languages(t, data):
    colors = [t["red"], t["gold"], t["red_text"], t["gold_mid"], t["red_mid"]]
    body = [
        f"<style>{REDUCED} {{.bar{{transform-box:fill-box;transform-origin:left;animation:fill 1.4s cubic-bezier(.2,.8,.3,1) both}}}}"
        "@keyframes fill{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}</style>",
        f'<rect x="0.5" y="0.5" width="411" height="231" rx="10" fill="none" stroke="{t["border"]}"/>',
        text(24, 40, "Linguagens mais usadas", 16, 600, t["text"]),
    ]
    for i, (name, share) in enumerate(data["languages"]):
        y = 70 + i * 32
        width = max(4, round(364 * share))
        body.append(text(24, y + 6, name, 14, 500, t["text"]))
        body.append(text(388, y + 6, f"{share * 100:.1f}%".replace(".", ","), 14, 500, t["muted"], "end"))
        body.append(f'<rect x="24" y="{y + 13}" width="364" height="6" rx="3" fill="{t["border"]}" fill-opacity=".6"/>')
        body.append(
            f'<rect class="bar" style="animation-delay:{i * 0.15:.2f}s" x="24" y="{y + 13}" width="{width}" '
            f'height="6" rx="3" fill="{colors[i]}"/>'
        )
    if not data["languages"]:
        body.append(text(24, 80, "Nenhuma linguagem encontrada.", 14, 400, t["muted"]))
    title = "Linguagens mais usadas. " + ", ".join(f"{n} {s * 100:.1f}%" for n, s in data["languages"])
    return svg(412, 238, title, "\n".join(body))


def main():
    data = collect()
    for name, t in THEMES.items():
        write("stats-heatmap", name, heatmap(t, data))
        write("stats-totals", name, totals(t, data))
        write("stats-languages", name, languages(t, data))


if __name__ == "__main__":
    main()
