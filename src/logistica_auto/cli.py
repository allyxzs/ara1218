import argparse, json, sys
from .core import analyze, chart_svg, demo_tasks
from .server import serve

TEXT = {
    "en": {"title": "ARA 1218 — Logistics Assistant (demo, 2026-12-17)",
           "saveable": "saveable", "week": "h/week", "month": "h/month",
           "score": "score", "total": "tasks", "coverage": "coverage",
           "checklist": "Checklist for the top priority",
           "steps": {"map_inputs": "Map inputs, outputs and owners",
                     "define_rules": "Write decision rules and exceptions",
                     "validate_data": "Add data validation for frequent errors",
                     "prototype": "Prototype on real examples",
                     "run_parallel": "Run manual and automated side by side",
                     "keep_human_review": "Keep human review for the rest",
                     "monitor_errors": "Monitor error rate after go-live",
                     "document": "Document the flow and train the team"}},
    "pt": {"title": "ARA 1218 — Assistente de Logística (demo, 2026-12-17)",
           "saveable": "economizável", "week": "h/semana", "month": "h/mês",
           "score": "score", "total": "tarefas", "coverage": "cobertura",
           "checklist": "Checklist da prioridade máxima",
           "steps": {"map_inputs": "Mapear entradas, saídas e responsáveis",
                     "define_rules": "Escrever regras de decisão e exceções",
                     "validate_data": "Adicionar validação para erros frequentes",
                     "prototype": "Prototipar com exemplos reais",
                     "run_parallel": "Rodar manual e automatizado lado a lado",
                     "keep_human_review": "Manter revisão humana no restante",
                     "monitor_errors": "Monitorar erros após a produção",
                     "document": "Documentar o fluxo e treinar a equipe"}},
    "es": {"title": "ARA 1218 — Asistente de Logística (demo, 2026-12-17)",
           "saveable": "ahorrable", "week": "h/semana", "month": "h/mes",
           "score": "puntuación", "total": "tareas", "coverage": "cobertura",
           "checklist": "Lista de pasos de la máxima prioridad",
           "steps": {"map_inputs": "Mapear entradas, salidas y responsables",
                     "define_rules": "Escribir reglas de decisión y excepciones",
                     "validate_data": "Añadir validación para errores frecuentes",
                     "prototype": "Prototipar con ejemplos reales",
                     "run_parallel": "Ejecutar manual y automatizado en paralelo",
                     "keep_human_review": "Mantener revisión humana en el resto",
                     "monitor_errors": "Monitorear errores tras la puesta en marcha",
                     "document": "Documentar el flujo y formar al equipo"}},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for r in summary["ranking"]:
        print(f"#{r['rank']} {r['name']:<30} {t['saveable']} "
              f"{r['saveable_hours_per_week']:>5} {t['week']} · "
              f"{r['saveable_hours_per_month']:>6} {t['month']} · "
              f"{t['score']} {r['score']}")
    print(f"{summary['count']} {t['total']} · {t['saveable']} "
          f"{summary['saveable_hours_per_week']} {t['week']} · "
          f"{summary['saveable_hours_per_month']} {t['month']} · "
          f"{t['coverage']} {summary['coverage_pct']}%")
    top = summary["checklists"][0]
    print(f"{t['checklist']}: {top['name']}")
    for i, step in enumerate(top["steps"], 1):
        print(f"  {i}. {t['steps'][step]}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1218 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1218")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_tasks()), a.lang)
        return 0
    if a.cmd == "plan":
        if not a.arg:
            print("usage: ara1218 plan exemplo/tarefas.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["tasks"]), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_tasks()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
