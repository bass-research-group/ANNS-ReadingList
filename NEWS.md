# News

All updates to this reading list, newest first. Generated from [`data/news.yaml`](data/news.yaml).

<sub>🔥 new papers · ⭐ highlight · 💡 suggested read (flagged automatically) · 📄 now published · 🧭 structure · 🔧 sources/automation · 📈 trend</sub>

- 2026-12: 🔥 14 new papers. Nine are from VLDB 2027 (PVLDB vol 20), five of them with code. They are CAMP-HNSW, NAVIS, Alloy, Prior-Free Cross-Modal Indexing, PolyGraph, SparsePath, StreamPLAID, HVMap and VADER. The rest are MERIT (VLDB'27, unconfirmed), Steiner-Hardness (VLDB'25), MicroNN and TigerVector (SIGMOD'25 industry), and a SIGMOD'26 survey.
- 2026-12: 📄 Now published in PVLDB vol 20 (were *accepted, to appear*), Black-Hole Attack, CORAL and HNSecW.
- 2026-12: ⭐ **VADER: Filtered Vector Search with Declarative Recall** [VLDB 2027]. It brings DARTH-style early termination to filtered search (Sweeping, ACORN, Filtered-ScaNN), reporting up to 25× speedup while meeting a target recall. It is the first query-time optimization aimed at filtered ANNS.
- 2026-12: ⭐ **CAMP-HNSW** [VLDB 2027]. A hardware–topology co-design: cache-aligned vector layout plus targeted graph rewiring for out-of-distribution (e.g., text-to-image) queries. Rare database work that treats the memory hierarchy as part of the index design.
- 2026-12: ⭐ **NAVIS** [VLDB 2027]. Concurrent search and update on an SSD-resident graph, cutting the per-insert "position-seeking" traversal. Dynamic updates are still unsupported by every hardware accelerator in this list.
- 2026-12: 📈 Multi-vector and cross-modal retrieval is growing (GEM, VecFlow-Chamfer, PolyGraph, StreamPLAID, CORAL, Prior-Free). Hybrid Search Algorithms grew from 3 to 6 papers; it may deserve its own sub-topic if the trend continues.
- 2026-12: 🧭 Added a Quick Index, New badges for papers from the latest update, and cross-listing. A paper that spans two sub-topics is listed once and pointed to from the other.
- 2026-12: 🔧 Fixed the monthly update workflow, which had failed since October. New sources added, the PVLDB volume page, the previous PVLDB volume's last issue, and two community lists (awesome-olap-paper, awesome-vector-ANN-search-papers). Title variants across sources are now matched.
- 2026-10: 🎉 Launched the reading list. 167 ANNS / vector-search papers (2025 on) from SOSP, OSDI, ASPLOS, SIGMOD, VLDB, MLSys, ISCA, MICRO, HPCA, SC and PPoPP, with code links for most of them.
- 2026-10: 🧭 Sub-topics restructured into four groups. Algorithms (indexing, search optimization & tuning, filtered, hybrid), Systems (GPU, out-of-core, distributed, vector DBs & other), Architecture (FPGA & in-storage, domain-specific accelerators) and Experiments & Analysis (benchmarks, workload characterization, surveys).
- 2026-10: 🔥 Added SIGMOD 2027 rounds 1–2 from the official accepted-papers page, the SC26 technical program, and the MICRO 2026 program.
- 2026-10: ⭐ MICRO 2026 has a cluster of in-flash / in-storage vector search, **NiF**, **WiFlash** and **D-NOVA**, plus **AMG** (AMX–GPU billion-scale IVF). Compute keeps moving deeper into the storage stack.
- 2026-10: ⭐ **RT-HiSS** [SC 2026]. Exact high-dimensional similarity search on GPU ray-tracing cores, a new use of fixed-function hardware for vector search.
- 2026-10: 🔧 Monthly automatic updates via GitHub Actions, drawing on DBLP, official accepted-paper pages and arXiv.
