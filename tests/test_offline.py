"""Offline tests: no network. Run with `python -m pytest`."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
import update  # noqa: E402
from readinglist import classify, load_config, load_papers, norm_title, relevance  # noqa: E402

FIX = ROOT / "tests" / "fixtures"
CFG = load_config()


def test_data_is_valid():
    papers = load_papers()
    build.check(papers, CFG)
    for p in papers:
        assert p["year"] >= CFG["start_year"]
        assert p.get("authors"), p["title"]


def test_parse_sparql_toc():
    papers = update.parse_sparql_toc((FIX / "sparql-journals-pvldb-pvldb19-trimmed.json").read_text(), "VLDB", 2026)
    assert len(papers) == 30
    red = next(p for p in papers if p["title"].startswith("RED-ANNS"))
    assert red["url"].startswith("https://www.vldb.org/pvldb/vol19/")
    assert all(not a[-4:].isdigit() for p in papers for a in p["authors"])  # homonym suffix dropped


def test_merge_matches_known_and_skips_excluded():
    papers = load_papers()
    before = len(papers)
    records = update.parse_sparql_toc((FIX / "sparql-journals-pvldb-pvldb19-trimmed.json").read_text(), "VLDB", 2026)
    added, _ = update.merge(papers, records, CFG, log=lambda m: None)
    titles = {norm_title(p["title"]) for p in added}
    assert norm_title("RT-RkNN: Reverse k Nearest Neighbor Queries as a Graphics Ray Casting Problem") not in titles
    assert norm_title("RED-ANNS: A RDMA-Enabled Distributed Framework for Graph-Based Approximate Nearest Neighbor Search") not in titles
    assert len(papers) == before + len(added)


def test_accepted_paper_is_promoted_when_published():
    papers = [{"title": "Some Vector Search Paper", "authors": ["A. Author", "et al."], "venue": "SIGMOD",
               "year": 2027, "category": "indexing-algorithm", "status": "accepted", "source": "preprint",
               "arxiv": "https://arxiv.org/abs/2601.00001"}]
    rec = {"title": "Some vector search paper.", "authors": ["A. Author", "B. Author"], "venue": "SIGMOD",
           "year": 2027, "url": "https://doi.org/10.1145/1", "source": "dblp"}
    added, _ = update.merge(papers, [rec], CFG, log=lambda m: None)
    assert not added
    assert "status" not in papers[0] and papers[0]["url"] == rec["url"]
    assert papers[0]["authors"] == ["A. Author", "B. Author"]


def test_arxiv_acceptance_and_code():
    entries = list(update.arxiv_entries((FIX / "arxiv-feed.xml").read_text()))
    assert entries and all(e["arxiv"].startswith("https://arxiv.org/abs/") for e in entries)
    assert update.accepted_venue_year("Accepted to SIGMOD 2027", ["SIGMOD"], 2027)
    assert update.accepted_venue_year("To appear in VLDB'27", ["VLDB"], 2027)
    assert not update.accepted_venue_year("Under submission to SIGMOD 2027", ["SIGMOD"], 2027)
    assert not update.accepted_venue_year("Accepted to ESC 2027", ["SC"], 2027)
    e = {"comment": "Code: https://github.com/foo/bar.", "summary": ""}
    assert update.find_code(e) == "https://github.com/foo/bar"


def test_expand_keys():
    assert update.expand("journals/pvldb/pvldb{year-2007}", 2026) == "journals/pvldb/pvldb19"
    assert update.expand("conf/asplos/asplos{year}-{vol}", 2027, 2) == "conf/asplos/asplos2027-2"


def test_classifier():
    assert relevance("Fast Graph-Based Approximate Nearest Neighbor Search", CFG) == "strong"
    assert relevance("A RAG Serving System", CFG) == "weak"
    assert relevance("Transaction Processing on CXL", CFG) is None
    cases = {
        ("VecBench: A Benchmark for Filtered Vector Search: [Experiments & Analysis]", "SIGMOD"): "benchmark",
        ("WiFlash: Approximate Nearest Neighbor Search Inside Flash Cell Array", "MICRO"): "fpga-in-storage",
        ("Fast Graph Vector Search on FPGAs", "VLDB"): "fpga-in-storage",
        ("MFNNS: A Multiplier-Free Near-Memory Accelerator for Graph-based ANNS", "MICRO"): "domain-specific-accelerator",
        ("Billion-Scale ANNS on Real-World PIM", "SC"): "domain-specific-accelerator",
        ("Characterizing Vector Search Workloads on CPUs", "ISCA"): "characterization",
        ("Vector Databases: A Survey", "VLDB"): "survey",
        ("Accelerating Graph Indexing for ANNS on Modern CPUs", "SIGMOD"): "indexing-algorithm",
        ("Billion-Scale Vector Search on a Single GPU", "SIGMOD"): "gpu-system",
        ("RDMA-Enabled Distributed ANNS", "VLDB"): "distributed-system",
        ("Vector Search on Modern SSDs", "VLDB"): "out-of-core-system",
        ("Range-Filtered Approximate Nearest Neighbor Search", "VLDB"): "filtered-algorithm",
        ("Multi-Vector Retrieval with Graphs", "SIGMOD"): "hybrid-algorithm",
        ("When Enough is Enough: Rank-Aware Early Termination for Vector Search", "MLSys"): "search-optimization",
        ("ANNiE: A Learned Query Cost Estimator for Graph-Based ANN Search", "VLDB"): "search-optimization",
        ("A Topology-Aware Localized Update Strategy for Graph-Based ANN Index", "VLDB"): "indexing-algorithm",
    }
    for (title, venue), want in cases.items():
        assert classify(title, venue, CFG) == want, title


def test_listing_renders_every_category():
    text = build.listing(load_papers(), CFG)
    for cat in CFG["categories"].values():
        assert cat["description"] in text


def test_official_page_parser():
    html = """<html><body><h2>Round 1</h2><ul>
    <li><strong>Metric Algebra: Embedding-Independence in Vector Databases</strong><br>
    Alice Smith (University of Edinburgh), Bob Jones (University of Edinburgh)</li>
    <li><strong>Efficient Transaction Processing on CXL</strong><br>Carol White (MIT)</li>
    <li><b>Fast Graph-Based Approximate Nearest Neighbor Search on SSDs</b></li>
    </ul></body></html>"""
    recs = update.parse_official_page(html, "SIGMOD", 2027, CFG)
    assert [r["title"] for r in recs] == ["Metric Algebra: Embedding-Independence in Vector Databases",
                                         "Fast Graph-Based Approximate Nearest Neighbor Search on SSDs"]
    assert recs[0]["authors"] == ["Alice Smith", "Bob Jones"]
    assert recs[1]["authors"] == ["(see program)"]
    # a placeholder author list in the data gets replaced by the program's names
    papers = [{"title": recs[0]["title"], "authors": ["University of Edinburgh authors (to be filled in)"],
               "venue": "SIGMOD", "year": 2027, "category": "indexing-algorithm", "status": "accepted"}]
    update.merge(papers, recs, CFG, log=lambda m: None)
    assert papers[0]["authors"] == ["Alice Smith", "Bob Jones"]
    assert papers[0]["status"] == "accepted"


def test_official_page_real_excerpt():
    """Excerpt of https://2027.sigmod.org/sigmod_papers.shtml as text (bulleted, affiliations in parentheses)."""
    recs = update.parse_official_page((FIX / "sigmod2027-papers-excerpt.txt").read_text(), "SIGMOD", 2027, CFG)
    titles = [r["title"] for r in recs]
    assert len(titles) == 12
    assert "All-in-one Graph-based Indexing for Hybrid Search on GPUs" in titles
    assert not any("Jaro-Winkler" in t or "Community Search" in t for t in titles)
    jing = next(r for r in recs if r["title"].startswith("Reverse Neighbor"))
    assert jing["authors"][0] == "Liuchang JING" and len(jing["authors"]) == 5  # nested parentheses removed


def test_official_page_linklings_program():
    """Excerpt of https://sc26.conference-program.com/ (author names run together)."""
    recs = update.parse_official_page((FIX / "sc26-program-excerpt.txt").read_text(), "SC", 2026, CFG)
    assert [r["title"][:7] for r in recs] == ["RT-HiSS", "PIMCQG:"]
    assert recs[0]["authors"] == ["Revanth Reddy Munugala", "Michael Gowanlock"]
    assert recs[1]["authors"][-1] == "Amelie Chi Zhou" and len(recs[1]["authors"]) == 6


def test_official_page_micro_program():
    """Excerpt of https://www.microarch.org/micro59/program/ (authors grouped by affiliation)."""
    recs = update.parse_official_page((FIX / "micro2026-program-excerpt.txt").read_text(), "MICRO", 2026, CFG)
    assert [r["title"].split(":")[0] for r in recs] == ["AMG", "NiF", "MFNNS", "WiFlash", "D-NOVA"]
    amg = recs[0]["authors"]
    assert amg[4:7] == ["Sungju Kim", "Hyunkyun Shin", "Daehoon Kim"] and len(amg) == 8
    assert recs[-1]["authors"][-1] == "Mingu Kang"  # nested parentheses in the affiliation
    assert update.expand("https://www.microarch.org/micro{year-1967}/program/", 2026).endswith("micro59/program/")


def test_official_page_html_with_wrapped_titles():
    """Regression for the 2026-12-03 run: wrapped titles, entities and non-papers on a real HTML page."""
    recs = update.parse_official_page((FIX / "sigmod-papers-wrapped.html").read_text(), "SIGMOD", 2026, CFG)
    titles = [r["title"] for r in recs]
    assert titles == [
        "Through the Lens of Hubness: A Revisit on Graph-Based Approximate Nearest Neighbor Search: "
        "[Experiments & Analysis]",
        "FlashANNS: GPU-Driven Asynchronous I/O Pipelining for Eliminating Storage-Compute Bottlenecks in "
        "Billion-Scale Similarity Search",
        "AMG: AMX–GPU Cooperative Acceleration of Billion-Scale ANNS via GEMM Reformulation",
    ]
    assert recs[0]["authors"] == ["Alice Smith", "Bob Jones"]
    # every one of them is already in the list, so merging adds nothing
    papers = load_papers()
    before = len(papers)
    added, _ = update.merge(papers, recs, CFG, log=lambda m: None)
    assert not added and len(papers) == before


def test_cut_off_titles_are_dropped_and_near_duplicates_matched():
    page = "* CMANNS: GPU-Accelerated Graph Index Construction for ANNS via Compute–\nBob (U)\n"
    assert update.parse_official_page(page, "SIGMOD", 2026, CFG) == []
    papers = load_papers()
    rec = {"title": "CMANNS: GPU-Accelerated Graph Index Construction for ANNS via Compute-Memory",
           "authors": ["(see program)"], "venue": "SIGMOD", "year": 2026, "source": "program"}
    added, _ = update.merge(papers, [rec], CFG, log=lambda m: None)
    assert not added
    assert update.NON_PAPER.search("Reproducibility Report for SC25 Paper DRIM-ANN")


def test_community_list_parser():
    recs = update.parse_community_list((FIX / "community-lists-excerpt.md").read_text(), CFG)
    by = {r["title"].split(":")[0]: r for r in recs}
    assert set(by) == {"CAMP-HNSW", "Fast Label-Filtering Approximate Nearest Neighbor Search via Progressive "
                       "Label Set Stratification", "MERIT", "GustANN", "Filtered Vector Search",
                       "UAccelerating Approximate Nearest Neighbor Search in Hierarchical Graphs"}  # no arXiv/2019
    assert (by["CAMP-HNSW"]["venue"], by["CAMP-HNSW"]["year"]) == ("VLDB", 2027)
    assert "status" not in by["CAMP-HNSW"] and by["CAMP-HNSW"]["url"].endswith("p438-jin.pdf")
    assert by["MERIT"]["status"] == "accepted" and by["MERIT"]["arxiv"].endswith("2607.29173")


def test_title_variants_match_known_papers():
    """Variants seen across sources: system-name prefix, renamed subtitle, typo."""
    recs = update.parse_community_list((FIX / "community-lists-excerpt.md").read_text(), CFG)
    variants = [r for r in recs if r["title"].split(":")[0] in
                ("GustANN", "Filtered Vector Search", "UAccelerating Approximate Nearest Neighbor Search in "
                 "Hierarchical Graphs")]
    papers = load_papers()
    added, _ = update.merge(papers, variants, CFG, log=lambda m: None)
    assert added == []
    # ...while two different papers with similar titles stay apart
    assert update.near_duplicate(norm_title("Dynamic Graph Indexing for Label-Filtered Approximate Nearest "
                                            "Neighbor Search"),
                                 {norm_title("Efficient Dynamic Indexing for Range Filtered Approximate Nearest "
                                             "Neighbor Search"): {}}, fuzzy=True) is None


def test_pvldb_volume_in_arxiv_comment_and_rollover_issue():
    assert update.accepted_venue_year("Accepted to PVLDB Vol. 20", ["VLDB"], 2027, volume="20")
    assert update.accepted_venue_year("To appear in PVLDB 20(3)", ["VLDB"], 2027, volume="20")
    assert not update.accepted_venue_year("PVLDB 19 (2026)", ["VLDB"], 2027, volume="20")
    text = (FIX / "sparql-journals-pvldb-pvldb19-trimmed.json").read_text()
    assert update.parse_sparql_toc(text, "VLDB", 2026, issues={"999"}) == []


def test_news_auto_bullets_keep_hand_written_ones(tmp_path, monkeypatch):
    import readinglist
    news_file = tmp_path / "news.yaml"
    news_file.write_text("- month: 2027-01\n  items:\n  - {type: highlight, text: hand-written}\n")
    monkeypatch.setattr(readinglist, "NEWS", news_file)
    added = [{"title": "TridentANN: Fast ANNS", "venue": "ISCA", "year": 2026, "category": "indexing-algorithm"},
             {"title": "Some Filtered Vector Search Paper", "venue": "SIGMOD", "year": 2027,
              "category": "filtered-algorithm"},
             {"title": "Plain Graph Index", "venue": "VLDB", "year": 2027, "category": "indexing-algorithm"}]
    published = [{"title": "Black-Hole Attack: X", "venue": "VLDB", "year": 2027}]
    update.add_news(added, published, CFG, month="2027-01")
    items = readinglist.load_news()[0]["items"]
    assert items[0] == {"type": "highlight", "text": "hand-written"}
    types = [i["type"] for i in items[1:]]
    assert types == ["new", "suggested", "suggested", "published"]  # the plain graph paper is not flagged
    assert "3 new papers" in items[1]["text"] and all(i.get("auto") for i in items[1:])
    update.add_news([], [], CFG, month="2027-02")  # nothing new: no empty month entry
    assert [e["month"] for e in readinglist.load_news()] == ["2027-01"]


def test_news_renders_newest_first():
    news = [{"month": "2026-10", "items": [{"type": "launch", "text": "a"}]},
            {"month": "2026-12", "items": [{"type": "new", "text": "b"}]}]
    lines = build.news_lines(news)
    assert lines[0].startswith("- 2026-12:") and lines[1].startswith("- 2026-10:")


def test_cross_listing_points_instead_of_duplicating():
    papers = load_papers()
    build.CATEGORY_NAMES.update({k: c["name"] for k, c in CFG["categories"].items()})
    text = build.listing(papers, CFG)
    vader = next(p for p in papers if p["title"].startswith("VADER"))
    assert text.count(f"**{vader['title']}**") == 1           # one full entry, in the primary sub-topic
    assert f"](#{build.paper_anchor(vader)})" in text         # plus a pointer from Filtered ANNS
    assert "Also in: Filtered ANNS Algorithms" in text
    assert build.short_label("VecBench: A Controllable Benchmark: [Experiments & Analysis]") == "VecBench"


def test_new_badge_marks_latest_update_only():
    papers = [{"added": "2026-10"}, {"added": "2026-12"}, {}]
    assert build.new_months(papers, {"new_badge_updates": 1}) == {"2026-12"}
    assert build.new_months(papers, {"new_badge_updates": 2}) == {"2026-12", "2026-10"}
