import json, os, urllib.request
from pathlib import Path
from datetime import date
from xml.sax.saxutils import escape

query = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""
request = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query":query,"variables":{"login":os.environ["PROFILE_LOGIN"]}}).encode(),
    headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],
             "Content-Type":"application/json","User-Agent":"profile-activity"},
)
with urllib.request.urlopen(request, timeout=30) as response:
    data=json.load(response)
if data.get("errors"): raise RuntimeError(data["errors"])
calendar=data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks=calendar["weeks"]
max_count=max((d["contributionCount"] for w in weeks for d in w["contributionDays"]),default=0)
colors=["#302634","#6b314b","#a84965","#dc7996","#f6bdd0"]
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 224" role="img" aria-label="Mapa das contribuições nos últimos 12 meses">',
     '<rect width="960" height="224" rx="12" fill="#191522"/>',
     '<g font-family="Verdana,Arial,sans-serif">',
     '<text x="28" y="36" font-size="21" font-weight="bold" fill="#f8d4df">Contribuições nos últimos 12 meses</text>',
     f'<text x="28" y="60" font-size="13" fill="#d4bec9">{calendar["totalContributions"]} contribuições visíveis para a consulta</text>']
for i,w in enumerate(weeks):
    for d in w["contributionDays"]:
        n=d["contributionCount"]
        level=0 if n==0 else min(4,1+(3*n)//max(1,max_count))
        day=date.fromisoformat(d["date"])
        row=(day.weekday()+1)%7
        out.append(f'<rect x="{28+i*17}" y="{78+row*17}" width="14" height="14" rx="2" fill="{colors[level]}"><title>{day.isoformat()}: {n}</title></rect>')
for i,c in enumerate(colors): out.append(f'<rect x="{760+i*18}" y="204" width="14" height="14" rx="2" fill="{c}"/>')
out+=['<text x="710" y="215" font-size="11" fill="#d4bec9">Menos</text>','<text x="855" y="215" font-size="11" fill="#d4bec9">Mais</text>','</g></svg>']
Path("assets/activity.svg").write_text("".join(out),encoding="utf-8")
