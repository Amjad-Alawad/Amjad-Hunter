import csv
import json
from datetime import datetime
from html import escape
from pathlib import Path


def save(username, results, folder="reports", manual=None):
    out = Path(folder)
    out.mkdir(exist_ok=True)
    base = out / f"{username}_{datetime.now():%Y%m%d_%H%M%S}"
    rows = [{"site": s, "state": st, "url": u} for s, st, u in sorted(results)]
    base.with_suffix(".json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    with base.with_suffix(".csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, ["site", "state", "url"])
        writer.writeheader()
        writer.writerows(rows)
    items = "".join(f'<li><a href="{escape(r["url"])}">{escape(r["site"])}</a></li>'
                    for r in rows if r["state"] == "found")
    def links(pairs):
        return "".join(f'<li><a href="{escape(u)}">{escape(n)}</a></li>' for n, u in pairs)

    extra = (f"<h2>Check yourself (not verified)</h2><ul>{links((manual or {}).items())}</ul>"
             f"<details><summary>Unknown sites</summary><ul>"
             f"{links((r['site'], r['url']) for r in rows if r['state'] == 'unknown')}</ul></details>")
    page = base.with_suffix(".html")
    page.write_text(
        '<!doctype html><meta charset="utf-8"><title>Amjad Hunter</title>'
        '<body style="background:#0d1117;color:#eee;font-family:monospace;padding:2rem">'
        f"<style>a{{color:#ff7b00}}</style><h1>Amjad Hunter: {escape(username)}</h1><ul>{items}</ul>{extra}",
        encoding="utf-8")
    return page
