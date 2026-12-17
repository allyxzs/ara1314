"""ARA 1314 Museum Atelier core: score museum-inspired workshop projects.

Pure and offline. Scoring is transparent: theme match (40), material
coverage (30), time fit (20) and audience fit (10) = 100 points.
"""
import math

AUDIENCES = ("children", "teens", "adults", "seniors", "mixed")
REFERENCE_DATE = "2026-12-17"
DEMO = {'audience': 'teens', 'minutes': 90, 'group_size': 24, 'materials': ['cardboard', 'paper', 'glue', 'scissors', 'paint', 'fabric', 'string', 'magnifier'], 'themes': ['photography', 'craft', 'sea']}

# steps: (code, share of total minutes)
CATALOG = [
    {"id": "object-detectives", "themes": ["photography", "history", "craft"],
     "materials": ["paper", "magnifier", "pencil"], "minutes": 60,
     "audiences": ["children", "teens", "mixed"], "difficulty": 1,
     "steps": [("observe", 0.30), ("sketch", 0.30), ("hypothesize", 0.25), ("present", 0.15)]},
    {"id": "mosaic-tile", "themes": ["craft", "sea", "geometry"],
     "materials": ["cardboard", "paper", "glue", "scissors"], "minutes": 90,
     "audiences": ["children", "teens", "adults", "seniors", "mixed"], "difficulty": 2,
     "steps": [("observe", 0.15), ("design", 0.20), ("make", 0.50), ("present", 0.15)]},
    {"id": "miniature-gallery", "themes": ["photography", "architecture", "craft"],
     "materials": ["cardboard", "paper", "glue", "scissors", "paint"], "minutes": 120,
     "audiences": ["teens", "adults", "mixed"], "difficulty": 3,
     "steps": [("observe", 0.15), ("design", 0.25), ("build", 0.45), ("curate", 0.15)]},
    {"id": "shadow-theatre", "themes": ["storytelling", "history", "sea"],
     "materials": ["cardboard", "scissors", "lamp", "fabric"], "minutes": 90,
     "audiences": ["children", "teens", "mixed"], "difficulty": 2,
     "steps": [("story", 0.20), ("design", 0.20), ("build", 0.35), ("perform", 0.25)]},
    {"id": "sound-map", "themes": ["sea", "nature", "photography"],
     "materials": ["paper", "pencil", "string"], "minutes": 45,
     "audiences": ["children", "teens", "adults", "seniors", "mixed"], "difficulty": 1,
     "steps": [("listen", 0.35), ("map", 0.40), ("present", 0.25)]},
    {"id": "textile-banner", "themes": ["craft", "history", "storytelling"],
     "materials": ["fabric", "string", "scissors", "paint"], "minutes": 105,
     "audiences": ["teens", "adults", "seniors", "mixed"], "difficulty": 2,
     "steps": [("observe", 0.15), ("design", 0.20), ("make", 0.50), ("present", 0.15)]},
]

def validate(brief):
    if not isinstance(brief, dict):
        raise ValueError("brief must be a JSON object")
    audience = brief.get("audience", "mixed")
    if audience not in AUDIENCES:
        raise ValueError("audience must be one of " + ", ".join(AUDIENCES))
    minutes = brief.get("minutes")
    if not isinstance(minutes, (int, float)) or not (15 <= minutes <= 480):
        raise ValueError("minutes must be between 15 and 480")
    group = brief.get("group_size", 12)
    if not isinstance(group, int) or not (1 <= group <= 500):
        raise ValueError("group_size must be an integer between 1 and 500")
    def strlist(key):
        v = brief.get(key, [])
        if not isinstance(v, list) or any(not isinstance(x, str) or not x.strip() for x in v):
            raise ValueError(key + " must be a list of non-empty strings")
        return sorted({x.strip().lower() for x in v})
    return {"audience": audience, "minutes": int(minutes), "group_size": group,
            "materials": strlist("materials"), "themes": strlist("themes")}

def _time_fit(available, ideal):
    ratio = available / ideal
    if 0.85 <= ratio <= 1.4:
        return 20.0
    if ratio < 0.85:
        return round(20.0 * ratio / 0.85, 1)
    return round(max(8.0, 20.0 - (ratio - 1.4) * 8), 1)

def plan(brief):
    b = validate(brief)
    have = set(b["materials"]); want_themes = set(b["themes"])
    projects = []
    for tpl in CATALOG:
        matched = sorted(want_themes & set(tpl["themes"]))
        theme_pts = 40.0 * len(matched) / max(1, len(want_themes)) if want_themes else 20.0
        missing = [x for x in tpl["materials"] if x not in have]
        material_pts = 30.0 * (len(tpl["materials"]) - len(missing)) / len(tpl["materials"])
        time_pts = _time_fit(b["minutes"], tpl["minutes"])
        audience_pts = 10.0 if b["audience"] in tpl["audiences"] else 3.0
        score = round(theme_pts + material_pts + time_pts + audience_pts)
        steps, used = [], 0
        for i, (code, share) in enumerate(tpl["steps"]):
            mins = b["minutes"] - used if i == len(tpl["steps"]) - 1 else max(5, round(b["minutes"] * share))
            used += mins
            steps.append({"code": code, "minutes": mins})
        projects.append({
            "id": tpl["id"], "score": score, "difficulty": tpl["difficulty"],
            "ideal_minutes": tpl["minutes"], "matched_themes": matched,
            "missing_materials": missing, "ready": not missing,
            "breakdown": {"themes": round(theme_pts, 1), "materials": round(material_pts, 1),
                          "time": time_pts, "audience": audience_pts},
            "steps": steps,
            "per_participant": {x: 1 for x in tpl["materials"]},
        })
    projects.sort(key=lambda p: (-p["score"], p["id"]))
    return {"brief": b, "projects": projects, "best": projects[0]["id"],
            "facilitators": math.ceil(b["group_size"] / 12),
            "ready_count": sum(1 for p in projects if p["ready"])}

def chart_svg(result=None):
    r = result or plan(DEMO)
    rows = []
    for i, p in enumerate(r["projects"]):
        y = 70 + i * 38; wdt = round(p["score"] / 100 * 400)
        rows.append(f'<text x="24" y="{y+17}" fill="#fed7aa" font-family="sans-serif" font-size="15">{p["id"]}</text>'
                    f'<rect x="230" y="{y}" width="{wdt}" height="21" rx="10" fill="#ea580c"/>'
                    f'<text x="{242+wdt}" y="{y+17}" fill="#fff7ed" font-family="sans-serif" font-size="15" font-weight="700">{p["score"]}</text>')
    h = 96 + len(rows) * 38
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 %d" role="img" aria-label="Project scores">\n'
            '<rect width="720" height="%d" rx="24" fill="#160a03"/>\n'
            '<text x="24" y="42" fill="#fff7ed" font-family="sans-serif" font-size="22" font-weight="800">'
            'ARA 1314 · Project scores (demo)</text>\n%s\n</svg>\n' % (h, h, "\n".join(rows)))
