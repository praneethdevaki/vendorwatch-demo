#!/usr/bin/env python3
"""Deterministic impact sizing so the demo numbers are the same every run.

  impact.py assess --change-id HS-001 --vendor hubspot --type breaking \
      --deadline 2027-02-16 --summary "..." --endpoint "POST /oauth/v1/token" [--endpoint ...]
  impact.py set-ticket --change-id HS-001 --key VEN-6
  impact.py reset
"""
import argparse, ast, html, json, sys
from datetime import date, datetime
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "data" / "impact.xlsx"
DASH = ROOT / "dashboard.html"
METHODS = {"get", "post", "put", "patch", "delete"}
COLS = ["change_id", "vendor", "summary", "type", "deadline", "affected_actions",
        "affected_customers", "arr_at_risk_usd", "priority", "jira_key", "status"]


def scan(vendor):
    """Map 'METHOD /path' -> [(action, file:line)] by parsing the connector code."""
    f = ROOT / "connectors" / f"{vendor}.py"
    if not f.exists():
        sys.exit(f"No connector for vendor '{vendor}'")
    found = {}
    for fn in ast.parse(f.read_text()).body:
        if not isinstance(fn, ast.FunctionDef):
            continue
        for n in ast.walk(fn):
            if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and n.func.attr in METHODS and n.args
                    and isinstance(n.args[0], ast.Constant)):
                key = f"{n.func.attr.upper()} {n.args[0].value}"
                found.setdefault(key, []).append(
                    (f"{vendor}.{fn.name}", f"connectors/{vendor}.py:{n.lineno}"))
    return found


def rows(ws):
    head = [c.value for c in ws[1]]
    return [dict(zip(head, r)) for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]


def find_row(ws, change_id):
    for i in range(2, ws.max_row + 1):
        if ws.cell(i, 1).value == change_id:
            return i
    return None


def assess(a):
    wb = load_workbook(BOOK)
    code = scan(a.vendor)
    hits = [h for e in a.endpoint for h in code.get(e.strip(), [])]
    actions = sorted({h[0] for h in hits})
    usage = [u for u in rows(wb["usage"]) if u["action"] in actions]
    ids = {u["customer_id"] for u in usage}
    affected = sorted((c for c in rows(wb["customers"]) if c["customer_id"] in ids),
                      key=lambda c: -c["arr_usd"])
    arr = sum(c["arr_usd"] for c in affected)
    breaking = a.type == "breaking"
    days = (date.fromisoformat(a.deadline) - date.today()).days if a.deadline else None

    if not breaking:
        priority, status, arr_risk = "None", "No action", 0
    else:
        arr_risk = arr
        priority = ("P1" if (days is not None and days <= 90 and arr >= 200000)
                    else "P2" if arr >= 50000 else "P3")
        status = "Needs ticket" if actions else "Not used"

    ws = wb["changes"]
    i = find_row(ws, a.change_id)
    old_key = ws.cell(i, COLS.index("jira_key") + 1).value if i else None
    if old_key:
        status = "Ticketed"
    values = [a.change_id, a.vendor, a.summary, a.type, a.deadline or "",
              ", ".join(actions), len(affected), arr_risk, priority, old_key or "", status]
    i = i or ws.max_row + 1
    for c, v in enumerate(values, 1):
        ws.cell(i, c, v)
    ws.cell(i, 8).number_format = "$#,##0"
    wb.save(BOOK)
    render(wb)
    print(json.dumps({
        "change_id": a.change_id, "type": a.type, "priority": priority, "status": status,
        "existing_jira_key": old_key, "days_to_deadline": days,
        "affected_actions": [{"action": x, "location": y} for x, y in sorted(set(hits))],
        "affected_customers": len(affected), "arr_at_risk_usd": arr_risk,
        "top_customers": [{"name": c["name"], "tier": c["tier"], "arr_usd": c["arr_usd"]}
                          for c in affected[:5]],
        "calls_30d": sum(u["calls_30d"] for u in usage),
        "unmatched_endpoints": [e for e in a.endpoint if e.strip() not in code],
    }, indent=2))


def set_ticket(a):
    wb = load_workbook(BOOK)
    ws = wb["changes"]
    i = find_row(ws, a.change_id)
    if not i:
        sys.exit(f"{a.change_id} has not been assessed yet")
    ws.cell(i, COLS.index("jira_key") + 1, a.key)
    ws.cell(i, COLS.index("status") + 1, "Ticketed")
    wb.save(BOOK)
    render(wb)
    print(f"{a.change_id} -> {a.key}")


def reset(_):
    wb = load_workbook(BOOK)
    ws = wb["changes"]
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)
    wb.save(BOOK)
    render(wb)
    print("Reset: change log and dashboard cleared. Delete or close demo tickets in Jira too.")


def render(wb):
    e = lambda v: html.escape(str(v if v is not None else ""))
    data = rows(wb["changes"])
    live = [r for r in data if r["type"] == "breaking"]
    names = set()
    for r in live:
        acts = set(str(r["affected_actions"]).split(", "))
        names |= {u["customer_id"] for u in rows(wb["usage"]) if u["action"] in acts}
    total = sum(c["arr_usd"] for c in rows(wb["customers"]) if c["customer_id"] in names)
    dated = [date.fromisoformat(r["deadline"]) for r in live if r["deadline"]]
    nxt = f"{(min(dated) - date.today()).days} days" if dated else "-"
    cards = [("Changes reviewed", len(data)), ("Breaking", len(live)),
             ("Customers affected", len(names)), ("ARR at risk", f"${total:,.0f}"),
             ("Next deadline", nxt)]
    body = "".join(
        f"<tr><td><b>{e(r['change_id'])}</b><br><small>{e(r['vendor'])}</small></td>"
        f"<td>{e(r['summary'])}<br><small>{e(r['affected_actions'])}</small></td>"
        f"<td><span class='p {e(r['priority'])}'>{e(r['priority'])}</span></td>"
        f"<td>{e(r['deadline'])}</td><td>{e(r['affected_customers'])}</td>"
        f"<td>${r['arr_at_risk_usd'] or 0:,.0f}</td>"
        f"<td>{e(r['status'])}<br><small>{e(r['jira_key'])}</small></td></tr>" for r in data
    ) or "<tr><td colspan='7'>No changes reviewed yet.</td></tr>"
    DASH.write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta http-equiv="refresh" content="3"><title>VendorWatch</title>
<style>body{{font:15px system-ui,sans-serif;margin:32px;background:#f5f7fa;color:#17202e}}
.cards{{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}}
.c{{background:#fff;border:1px solid #dde3ec;border-radius:10px;padding:14px 20px;min-width:150px}}
.c b{{display:block;font-size:28px;margin-top:4px}}
table{{width:100%;border-collapse:collapse;background:#fff}}
th,td{{text-align:left;padding:10px;border-bottom:1px solid #e4e9f0;vertical-align:top}}
small{{color:#5d6b80}}.p{{padding:2px 8px;border-radius:6px;background:#e8ecf2}}
.P1{{background:#c62828;color:#fff}}.P2{{background:#f2a93b}}.P3{{background:#f7e08a}}</style>
<h1>VendorWatch</h1><small>Demo data. Updated {datetime.now():%d %b %Y %H:%M}</small>
<div class="cards">{"".join(f"<div class='c'>{k}<b>{v}</b></div>" for k, v in cards)}</div>
<table><tr><th>Change</th><th>What changed</th><th>Priority</th><th>Deadline</th>
<th>Customers</th><th>ARR at risk</th><th>Status</th></tr>{body}</table></html>""")


p = argparse.ArgumentParser()
s = p.add_subparsers(required=True)
x = s.add_parser("assess")
x.add_argument("--change-id", required=True)
x.add_argument("--vendor", required=True)
x.add_argument("--type", required=True, choices=["breaking", "non-breaking"])
x.add_argument("--summary", required=True)
x.add_argument("--deadline", default="")
x.add_argument("--endpoint", action="append", default=[])
x.set_defaults(f=assess)
x = s.add_parser("set-ticket")
x.add_argument("--change-id", required=True)
x.add_argument("--key", required=True)
x.set_defaults(f=set_ticket)
s.add_parser("reset").set_defaults(f=reset)
args = p.parse_args()
args.f(args)
