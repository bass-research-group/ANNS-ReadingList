"""Shared helpers: configuration, paper data files, title matching and auto-classification."""
import datetime
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "papers"
FIELDS = ["title", "authors", "venue", "year", "category", "also", "tags", "url", "pdf", "arxiv", "code",
          "status", "auto", "note", "source", "added"]
NEWS = ROOT / "data" / "news.yaml"
NEWS_ICONS = {"new": "\U0001F525", "published": "\U0001F4C4", "highlight": "\u2B50", "suggested": "\U0001F4A1",
              "structure": "\U0001F9ED", "sources": "\U0001F527", "launch": "\U0001F389", "trend": "\U0001F4C8"}


def load_config():
    return yaml.safe_load((ROOT / "config.yaml").read_text())


def current_year():
    return datetime.datetime.now(datetime.timezone.utc).year


def load_papers():
    papers = []
    for f in sorted(DATA.glob("*.yaml")):
        papers += yaml.safe_load(f.read_text()) or []
    return papers


class _Dumper(yaml.SafeDumper):
    pass


def _represent_list(dumper, items):
    flow = all(isinstance(x, str) for x in items)
    return dumper.represent_sequence("tag:yaml.org,2002:seq", items, flow_style=flow)


_Dumper.add_representer(list, _represent_list)


def save_papers(papers):
    """Write one file per publication year, sorted by venue then title."""
    by_year = {}
    for p in papers:
        by_year.setdefault(p["year"], []).append(
            {k: p[k] for k in FIELDS if p.get(k) not in (None, [], "")})
    DATA.mkdir(parents=True, exist_ok=True)
    venues = list(load_config()["venues"])
    for year, ps in by_year.items():
        ps.sort(key=lambda p: (venues.index(p["venue"]), p["title"].lower()))
        text = yaml.dump(ps, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=1000)
        (DATA / f"{year}.yaml").write_text(text.replace("\n- title:", "\n\n- title:"))


def norm_title(title):
    """Normalize a title for matching: drop E&A suffixes, punctuation and case."""
    title = re.sub(r"[:\s]*\[?Experiments? (&|and) Analysis\]?\.?$", "", title, flags=re.I)
    return re.sub(r"[^a-z0-9]", "", title.lower())


def _any(patterns, text):
    return any(re.search(p, text, re.I) for p in patterns)


def relevance(title, cfg):
    """'strong', 'weak' or None, from the title keywords in config.yaml."""
    if _any(cfg["keywords"]["strong"], title):
        return "strong"
    if _any(cfg["keywords"]["weak"], title):
        return "weak"
    return None


def classify(title, venue, cfg):
    """Best-guess category from title keywords; a human should confirm it."""
    for key in cfg["classify_order"]:
        for rule in cfg["categories"][key].get("rules", []):
            if isinstance(rule, dict):
                if venue not in rule["venues"]:
                    continue
                rule = rule["pattern"]
            if re.search(rule, title, re.I):
                return key
    return cfg["default_category"]


def excluded_titles():
    path = ROOT / "data" / "excluded.txt"
    return {norm_title(line) for line in path.read_text().splitlines()
            if line.strip() and not line.startswith("#")}


def load_news():
    """News entries, newest month first: [{month: "2026-12", items: [{type, text, auto?}]}]."""
    return yaml.safe_load(NEWS.read_text()) if NEWS.exists() else []


def save_news(news):
    news.sort(key=lambda e: e["month"], reverse=True)
    header = ("# News shown in README.md (latest months) and NEWS.md (all). Newest month first.\n"
              "# type: new | published | highlight | suggested | structure | sources | launch | trend\n"
              "# Bullets with `auto: true` are written by scripts/update.py; all others are written by hand"
              " and never changed by it.\n")
    NEWS.write_text(header + yaml.dump(news, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=1000))
