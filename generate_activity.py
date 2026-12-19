"""Render the last 30 days of GitHub activity. Requires authenticated gh."""

import json
import subprocess
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def recent_days(login: str) -> list[tuple[date, int]]:
    raw = subprocess.check_output([
        "gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={login}",
        "--jq", ".data.user.contributionsCollection.contributionCalendar.weeks",
    ])
    days = [
        (date.fromisoformat(day["date"]), day["contributionCount"])
        for week in json.loads(raw)
        for day in week["contributionDays"]
    ][-30:]
    if len(days) != 30 or any(
        day != days[0][0] + timedelta(days=i) or count < 0
        for i, (day, count) in enumerate(days)
    ):
        raise ValueError("Expected 30 consecutive days of GitHub contributions")
    return days


def label(day: date) -> str:
    return f"{day:%b} {day.day}"


def render(days: list[tuple[date, int]]) -> str:
    total = sum(count for _, count in days)
    active = sum(count > 0 for _, count in days)
    peak_date, peak = max(days, key=lambda pair: pair[1])
    peak_text = f"Peak · {peak:,} on {label(peak_date)}" if peak else "No contributions"
    first, last = days[0][0], days[-1][0]
    start = label(first) if first.year == last.year else f"{label(first)}, {first.year}"
    period = f"{start} – {label(last)}, {last.year}"
    title = f"{total:,} contribution{'s' if total != 1 else ''}"
    subtitle = f"{active} active day{'s' if active != 1 else ''}"
    chart = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="265" viewBox="0 0 900 265" role="img" aria-labelledby="title desc">
  <title id="title">{title} · {period}</title>
  <desc id="desc">{subtitle}. {peak_text}.</desc>
  <style>
    text {{ font: 16px -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif; fill:#bac9e5 }}
    .total {{ font-size:26px; font-weight:700; fill:#f3f7ff }}
    .peak {{ font-size:19px; font-weight:600; fill:#74f2c7 }}
  </style>
  <rect width="900" height="265" rx="12" fill="#0a1225"/>
  <text class="total" x="32" y="42">{title}</text>
  <text x="32" y="69">{period}</text>
  <text class="peak" x="868" y="42" text-anchor="end">{peak_text}</text>
  <text x="868" y="69" text-anchor="end">{subtitle}</text>
  <path d="M30 101H870M30 155H870M30 209H870" stroke="#233351"/>"""]
    for i, (day, count) in enumerate(days):
        x = 44 + i * 28
        if not count:
            continue
        height = max(1, round(108 * count / peak))
        color = "#74f2c7" if count == peak else "#8baaff"
        chart.append(
            f'  <rect x="{x - 10}" y="{209 - height}" width="20" '
            f'height="{height}" rx="3" fill="{color}"><title>{day}: {count}</title></rect>'
        )
    for i in (0, 6, 12, 18, 24, 29):
        chart.append(f'  <text x="{44 + i * 28}" y="240" text-anchor="middle">{label(days[i][0])}</text>')
    return "\n".join([*chart, "</svg>", ""])


if __name__ == "__main__":
    profile = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    svg = render(recent_days(profile["github_username"]))
    (ROOT / "assets/activity.svg").write_text(svg, encoding="utf-8")
