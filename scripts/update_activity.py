#!/usr/bin/env python3
"""Regenerate assets/activity.svg (Editorial Zine Space Shooter) from GitHub GraphQL."""

import datetime
import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "the-prince-oss")
TOKEN = os.environ["GITHUB_TOKEN"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
            weekday
          }
        }
      }
    }
  }
}
"""

def fetch_calendar():
    body = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "the-prince-oss-activity-svg",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def level(c):
    if c == 0: return 0
    if c <= 2: return 1
    if c <= 5: return 2
    if c <= 10: return 3
    return 4

def render_svg(cal):
    total = cal["totalContributions"]
    weeks = cal["weeks"]
    colors = {0: "#22201B", 1: "#4C473E", 2: "#7A7265", 3: "#B8B0A0", 4: "#F2ECE1"}
    cw, ch, gx, gy = 10, 9, 4, 4
    sx, sy = cw + gx, ch + gy
    ox, oy = 62, 46

    static_cells, targets = [], []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            wd, c = d["weekday"], d["contributionCount"]
            x, y = ox + wi * sx, oy + wd * sy
            lv = level(c)
            if c > 0:
                targets.append((wi, wd, x, y, c, lv, d["date"]))
            else:
                static_cells.append(f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="1.5" fill="{colors[0]}"/>')

    targets.sort(key=lambda t: (t[0], -t[1]))
    n = len(targets)
    step_t = 1.25
    total_dur = max(4.0, (n + 1.5) * step_t)

    target_svg, laser_svg, score_texts = [], [], []
    running = 0
    ship_kt = ["0"]
    ship_vals = [f"{(targets[0][2] + cw/2) if targets else 420:.1f},160"]

    for i, (wi, wd, x, y, c, lv, date_str) in enumerate(targets):
        cx, cy = x + cw / 2, y + ch / 2
        t_arrive = (i * step_t) / total_dur
        t_fire = ((i + 0.35) * step_t) / total_dur
        t_hit = ((i + 0.62) * step_t) / total_dur
        t_clear = ((i + 0.72) * step_t) / total_dur
        t_end = ((i + 0.95) * step_t) / total_dur
        ship_kt.extend([f"{t_arrive:.4f}", f"{t_end:.4f}"])
        ship_vals.extend([f"{cx:.1f},160", f"{cx:.1f},160"])

        target_svg.append(f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="1.5" fill="{colors[0]}"/>')
        target_svg.append(
            f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="1.5" fill="{colors[lv]}">'
            f'<title>{date_str}: {c} contributions</title>'
            f'<animate attributeName="opacity" values="1;1;0;0;1" '
            f'keyTimes="0;{t_hit:.4f};{t_clear:.4f};0.96;1" dur="{total_dur:.2f}s" repeatCount="indefinite"/></rect>'
        )
        laser_svg.append(
            f'  <line x1="{cx:.1f}" y1="147" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#D64531" stroke-width="2" stroke-linecap="round" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t_fire:.4f};{t_hit:.4f};{t_clear:.4f};1" dur="{total_dur:.2f}s" repeatCount="indefinite"/></line>'
        )
        laser_svg.append(
            f'  <g transform="translate({cx:.1f},{cy:.1f})" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t_hit:.4f};{t_clear:.4f};{t_end:.4f};1" dur="{total_dur:.2f}s" repeatCount="indefinite"/>'
            f'<circle r="6" fill="none" stroke="#D64531" stroke-width="1"/>'
            f'<line x1="-8" y1="0" x2="8" y2="0" stroke="#F2ECE1" stroke-width="1.1"/>'
            f'<line x1="0" y1="-8" x2="0" y2="8" stroke="#F2ECE1" stroke-width="1.1"/>'
            f'<line x1="-5.5" y1="-5.5" x2="5.5" y2="5.5" stroke="#D64531" stroke-width="1"/>'
            f'<line x1="-5.5" y1="5.5" x2="5.5" y2="-5.5" stroke="#D64531" stroke-width="1"/>'
            f'</g>'
        )
        laser_svg.append(
            f'  <text x="{cx:.1f}" y="{y - 4:.1f}" text-anchor="middle" fill="#D64531" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="8.5" font-weight="700" opacity="0">+{c}'
            f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t_hit:.4f};{t_clear:.4f};{t_end:.4f};1" dur="{total_dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y-2:.1f};{y-2:.1f};{y-14:.1f};{y-14:.1f}" keyTimes="0;{t_hit:.4f};{t_end:.4f};1" dur="{total_dur:.2f}s" repeatCount="indefinite"/></text>'
        )
        running += c
        t_next = (((i + 1) + 0.62) * step_t) / total_dur if i + 1 < n else 0.96
        score_texts.append(
            f'  <text x="720" y="187" text-anchor="end" fill="#F2ECE1" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="10.5" font-weight="700" letter-spacing="0.8" opacity="0">SCORE {running}'
            f'<animate attributeName="opacity" values="0;0;1;1;0;0" '
            f'keyTimes="0;{t_hit-0.001:.4f};{t_hit:.4f};{t_next:.4f};{min(0.999, t_next+0.002):.4f};1" '
            f'dur="{total_dur:.2f}s" repeatCount="indefinite"/></text>'
        )

    ship_kt.append("1")
    ship_vals.append(ship_vals[0])
    t_first = (0.62 * step_t) / total_dur if n else 1.0
    score0 = (
        f'  <text x="720" y="187" text-anchor="end" fill="#F2ECE1" '
        f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
        f'font-size="10.5" font-weight="700" letter-spacing="0.8" opacity="1">SCORE 0'
        f'<animate attributeName="opacity" values="1;1;0;0;1" '
        f'keyTimes="0;{max(0.001, t_first-0.001):.4f};{t_first:.4f};0.96;1" '
        f'dur="{total_dur:.2f}s" repeatCount="indefinite"/></text>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="204" viewBox="0 0 846 204" role="img" aria-label="Editorial Zine Space Shooter Contribution Activity">
  <rect width="846" height="204" fill="#12110E"/>
  <rect x="0.5" y="0.5" width="845" height="203" fill="none" stroke="#2A2722"/>
  <line x1="20" y1="10" x2="826" y2="10" stroke="#F2ECE1" stroke-width="2"/>
  <line x1="20" y1="14" x2="826" y2="14" stroke="#6F695E" stroke-width="0.7"/>
  <rect x="20" y="21" width="6" height="6" fill="#D64531"/>
  <text x="32" y="28" fill="#D64531" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="9.5" font-weight="700" letter-spacing="1.4">SPACE SHOOTER</text>
  <text x="826" y="28" text-anchor="end" fill="#9E978A" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="9.5" letter-spacing="1.2">@{USERNAME.upper()} · LIVE SVG</text>
  <line x1="20" y1="36" x2="826" y2="36" stroke="#2A2722" stroke-width="1"/>
  <text x="24" y="67" fill="#726C62" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="8.5">MON</text>
  <text x="24" y="93" fill="#726C62" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="8.5">WED</text>
  <text x="24" y="119" fill="#726C62" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="8.5">FRI</text>
{chr(10).join(static_cells)}
{chr(10).join(target_svg)}
{chr(10).join(laser_svg)}
  <line x1="62" y1="170" x2="800" y2="170" stroke="#4C473E" stroke-width="0.9"/>
  <line x1="62" y1="172.5" x2="800" y2="172.5" stroke="#2A2722" stroke-width="0.7"/>
  <g transform="translate({ship_vals[0]})">
    <animateTransform attributeName="transform" type="translate"
      values="{'; '.join(ship_vals)}"
      keyTimes="{'; '.join(ship_kt)}"
      dur="{total_dur:.2f}s" repeatCount="indefinite"/>
    <path d="M0 -13 C4 -7 8 0 13 8 L4 6 L0 10 L-4 6 L-13 8 C-8 0 -4 -7 0 -13Z"
      fill="#12110E" stroke="#F2ECE1" stroke-width="1.1"/>
    <line x1="-8" y1="6" x2="-4" y2="2" stroke="#F2ECE1" stroke-width="0.55" opacity="0.7"/>
    <line x1="-5" y1="6" x2="-2" y2="1" stroke="#F2ECE1" stroke-width="0.55" opacity="0.7"/>
    <line x1="5" y1="6" x2="2" y2="1" stroke="#F2ECE1" stroke-width="0.55" opacity="0.7"/>
    <line x1="8" y1="6" x2="4" y2="2" stroke="#F2ECE1" stroke-width="0.55" opacity="0.7"/>
    <circle cx="0" cy="-2" r="2" fill="#D64531"/>
  </g>
  <rect x="20" y="180" width="7" height="7" fill="#D64531"/>
  <text x="33" y="187" fill="#9E978A" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="9" letter-spacing="1.0">GITHUB GRAPHQL · {n} TARGETS · UPDATED {datetime.date.today().isoformat()}</text>
{score0}
{chr(10).join(score_texts)}
  <text x="752" y="187" text-anchor="end" fill="#726C62" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="8.5">LESS</text>
  <rect x="758" y="179" width="9" height="9" rx="1.5" fill="{colors[0]}"/>
  <rect x="770" y="179" width="9" height="9" rx="1.5" fill="{colors[1]}"/>
  <rect x="782" y="179" width="9" height="9" rx="1.5" fill="{colors[2]}"/>
  <rect x="794" y="179" width="9" height="9" rx="1.5" fill="{colors[3]}"/>
  <rect x="806" y="179" width="9" height="9" rx="1.5" fill="{colors[4]}"/>
  <text x="820" y="187" fill="#726C62" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="8.5">MORE</text>
  <line x1="20" y1="194" x2="826" y2="194" stroke="#2A2722" stroke-width="0.9"/>
</svg>
"""

if __name__ == "__main__":
    svg = render_svg(fetch_calendar())
    out = Path("assets/activity.svg")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print(f"Wrote {out}")
