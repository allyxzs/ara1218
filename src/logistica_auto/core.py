"""Core of ARA 1218 Logistics Assistant.

Plans automation of repetitive logistics tasks: from how long each task
takes, how often it runs, how much of it is automatable and its error
rate, it estimates saveable hours, scores automation priority, ranks the
tasks and suggests a checklist for the top priorities. It only plans and
estimates locally; it executes no integration.
"""
from xml.sax.saxutils import escape

WEEKS_PER_MONTH = 52 / 12


def _num(task, field):
    try:
        return float(task[field])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"task {task.get('name', '?')}: missing/invalid {field}")


def validate(tasks):
    if not tasks or not isinstance(tasks, list):
        raise ValueError("no tasks")
    for t in tasks:
        if not isinstance(t, dict) or not t.get("name"):
            raise ValueError("task without name")
        if _num(t, "minutesPerRun") <= 0:
            raise ValueError(f"minutesPerRun must be > 0: {t['name']}")
        if _num(t, "runsPerWeek") <= 0:
            raise ValueError(f"runsPerWeek must be > 0: {t['name']}")
        for field in ("automatablePct", "errorRatePct"):
            if not 0 <= _num(t, field) <= 100:
                raise ValueError(f"{field} must be 0-100: {t['name']}")


def priority_score(saveable_hours_week, automatable_pct, error_rate_pct):
    """0-100: up to 50 for saveable time (capped at 10 h/week),
    up to 30 for automatable share, up to 20 for error rate."""
    return round(min(saveable_hours_week, 10.0) / 10.0 * 50
                 + automatable_pct * 0.3 + error_rate_pct * 0.2, 1)


def tier(score):
    return "high" if score >= 60 else "medium" if score >= 35 else "low"


def checklist(task):
    """Suggested step codes for a priority task (translated by CLI/web)."""
    steps = ["map_inputs", "define_rules"]
    if task["errorRatePct"] >= 5:
        steps.append("validate_data")
    steps += ["prototype", "run_parallel"]
    if task["automatablePct"] < 80:
        steps.append("keep_human_review")
    steps += ["monitor_errors", "document"]
    return steps


def analyze(tasks):
    validate(tasks)
    rows = []
    for t in tasks:
        minutes = _num(t, "minutesPerRun")
        runs = _num(t, "runsPerWeek")
        auto = _num(t, "automatablePct")
        err = _num(t, "errorRatePct")
        hours_week = minutes * runs / 60
        save_week = hours_week * auto / 100
        score = priority_score(save_week, auto, err)
        rows.append({
            "name": t["name"],
            "minutesPerRun": minutes, "runsPerWeek": runs,
            "automatablePct": auto, "errorRatePct": err,
            "hours_per_week": round(hours_week, 2),
            "hours_per_month": round(hours_week * WEEKS_PER_MONTH, 2),
            "saveable_hours_per_week": round(save_week, 2),
            "saveable_hours_per_month": round(save_week * WEEKS_PER_MONTH, 2),
            "saveable_hours_per_year": round(save_week * 52, 2),
            "errors_per_week": round(runs * err / 100, 2),
            "errors_avoidable_per_week": round(runs * err / 100 * auto / 100, 2),
            "score": score, "tier": tier(score),
        })
    ranked = sorted(rows, key=lambda r: (-r["score"],
                                         -r["saveable_hours_per_week"],
                                         r["name"]))
    for i, r in enumerate(ranked, 1):
        r["rank"] = i
        r["steps"] = checklist(r)
    total_week = sum(r["hours_per_week"] for r in rows)
    save_week = sum(r["saveable_hours_per_week"] for r in rows)
    return {
        "agent": "ara1218", "date": "2026-12-17", "count": len(rows),
        "total_hours_per_week": round(total_week, 2),
        "total_hours_per_month": round(total_week * WEEKS_PER_MONTH, 2),
        "saveable_hours_per_week": round(save_week, 2),
        "saveable_hours_per_month": round(save_week * WEEKS_PER_MONTH, 2),
        "saveable_hours_per_year": round(save_week * 52, 2),
        "coverage_pct": round(save_week / total_week * 100, 1) if total_week else 0.0,
        "errors_avoidable_per_week": round(
            sum(r["errors_avoidable_per_week"] for r in rows), 2),
        "top_task": ranked[0]["name"],
        "ranking": ranked,
        "checklists": [{"name": r["name"], "rank": r["rank"], "score": r["score"],
                        "steps": checklist(r)} for r in ranked[:3]],
    }


def demo_tasks():
    return [
        {"name": "Shipping label printing", "minutesPerRun": 6,
         "runsPerWeek": 120, "automatablePct": 90, "errorRatePct": 4},
        {"name": "Delivery status emails", "minutesPerRun": 4,
         "runsPerWeek": 90, "automatablePct": 85, "errorRatePct": 6},
        {"name": "Route spreadsheet updates", "minutesPerRun": 25,
         "runsPerWeek": 15, "automatablePct": 70, "errorRatePct": 8},
        {"name": "Freight invoice checking", "minutesPerRun": 12,
         "runsPerWeek": 40, "automatablePct": 75, "errorRatePct": 10},
        {"name": "Inventory count sheets", "minutesPerRun": 45,
         "runsPerWeek": 5, "automatablePct": 55, "errorRatePct": 12},
        {"name": "Returns sorting log", "minutesPerRun": 15,
         "runsPerWeek": 20, "automatablePct": 60, "errorRatePct": 5},
    ]


def chart_svg(tasks):
    s = analyze(tasks)
    ranked = s["ranking"]
    max_save = max(r["saveable_hours_per_week"] for r in ranked) or 1
    height = 120 + len(ranked) * 56
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {height}" '
           'role="img" aria-label="Saveable hours per week by task">',
           f'<rect width="880" height="{height}" fill="#171106"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" '
           'font-weight="700" fill="#fff7e0">ARA 1218 — Saveable hours/week '
           'by task (ranked)</text>',
           f'<text x="40" y="76" font-family="monospace" font-size="15" '
           f'fill="#f5c542">total {s["saveable_hours_per_week"]} h/week · '
           f'{s["saveable_hours_per_month"]} h/month · '
           f'coverage {s["coverage_pct"]}%</text>']
    for i, r in enumerate(ranked):
        y = 104 + i * 56
        w = r["saveable_hours_per_week"] / max_save * 430
        out.append(f'<text x="40" y="{y + 22}" font-family="monospace" '
                   f'font-size="14" fill="#ffe9b0">#{r["rank"]} '
                   f'{escape(r["name"])}</text>')
        out.append(f'<rect x="360" y="{y}" width="{w:.1f}" height="30" rx="15" '
                   'fill="#f5c542"/>')
        out.append(f'<text x="{372 + w:.1f}" y="{y + 21}" '
                   'font-family="monospace" font-size="14" fill="#fff7e0">'
                   f'{r["saveable_hours_per_week"]} h · score {r["score"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
