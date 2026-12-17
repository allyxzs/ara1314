"""CLI: demo | plan <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]"""
import json
import sys
from . import __version__
from .core import DEMO, chart_svg, plan
from .server import serve

TITLES = {"en": "ARA 1314 — Museum Atelier (demo, 2026-12-17)",
          "pt": "ARA 1314 — Ateliê de Museus (demo, 2026-12-17)",
          "es": "ARA 1314 — Taller de Museos (demo, 2026-12-17)"}

def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    b = result["brief"]
    print(f"audience {b['audience']} · {b['minutes']} minutes · group {b['group_size']} · facilitators {result['facilitators']}")
    for p in result["projects"]:
        missing = ", ".join(p["missing_materials"]) or "none"
        steps = " > ".join(f"{s['code']} {s['minutes']}m" for s in p["steps"])
        print(f"- {p['id']:<18} score {p['score']:>3} difficulty {p['difficulty']} missing [{missing}] steps {steps}")
    print(f"best {result['best']} · ready {result['ready_count']}/{len(result['projects'])}")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1] if i + 1 < len(args) else "en"
        args = args[:i] + args[i + 2:]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"ara1314 {__version__}")
        elif cmd == "demo":
            show(plan(DEMO), lang)
        elif cmd in ("plan", "planejar"):
            if len(args) < 2:
                raise ValueError("usage: ara1314 plan exemplo/projeto.json")
            with open(args[1], encoding="utf-8") as fh:
                show(plan(json.load(fh)), lang)
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(chart_svg())
            print(f"wrote {out}")
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | plan <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]", file=sys.stderr)
            return 2
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0
