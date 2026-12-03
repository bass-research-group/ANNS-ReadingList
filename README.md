# ANNS-ReadingList

A paper reading list for vector search and ANNS. 
We read papers from [system conferences](https://nebelwelt.net/pubstats/top-authors-sys.html) like [ISCA](https://iscaconf.org/), [VLDB](https://www.vldb.org/), [SIGMOD](https://sigmod.org/), [MICRO](https://microarch.org/), [ASPLOS](https://www.asplos-conference.org/), [HPCA](https://hpca-conf.org/), [OSDI, SOSP](https://www.usenix.org/conferences), [SC](https://supercomputing.org/), [PPoPP](https://ppopp25.sigplan.org/), [MLSys](https://mlsys.org/).

A few must-reads to get started on ANNS research:

1. [FAISS GPU](https://arxiv.org/pdf/1702.08734.pdf)
2. [HNSW](https://arxiv.org/ftp/arxiv/papers/1603/1603.09320.pdf) 
3. [DiskANN](https://proceedings.neurips.cc/paper_files/paper/2019/file/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Paper.pdf) [[Video](https://www.microsoft.com/en-us/research/video/research-talk-approximate-nearest-neighbor-search-systems-at-scale/)] [[Slides](https://cvpr.thecvf.com/media/cvpr-2023/Slides/18545_SzZdLZD.pdf)] [[Slides2](https://people.csail.mit.edu/jshun/6506-s24/lectures/lecture21-2.pdf)] 
4. [RaBitQ](https://dl.acm.org/doi/pdf/10.1145/3654970). [SIGMOD 2024]
5. [SymphonyQG](https://dl.acm.org/doi/10.1145/3709730) [SIGMOD 2025]
6. [ParlayANN](https://arxiv.org/pdf/2305.04359.pdf), [PPoPP 2024]
7. [CAGRA](https://arxiv.org/pdf/2308.15136.pdf), [ICDE 2024]
8. [BigFANN](https://chenxuhao.github.io/docs/vldb-2026.pdf), [VLDB 2026]

<!-- BEGIN INDEX -->
<a name="readme-index"></a>

## Quick Index

- [News](#news)
- [How this list is organized](#how-this-list-is-organized)
- [Coverage notes (last checked 2026-12-03)](#coverage-notes-last-checked-2026-12-03)
- [Automatic updates](#automatic-updates)
- [Editing the list](#editing-the-list)
- [Paper list](#paper-list)
  - [Algorithms](#algorithms) (77)
    - [ANNS Indexing Algorithms](#anns-indexing-algorithms) (35)
    - [ANNS Search Optimization & Tuning](#anns-search-optimization--tuning) (15)
    - [Filtered ANNS Algorithms](#filtered-anns-algorithms) (21)
    - [Hybrid Search Algorithms](#hybrid-search-algorithms) (6)
  - [Systems](#systems) (64)
    - [GPU-Accelerated ANNS Systems](#gpu-accelerated-anns-systems) (15)
    - [Out-of-Core ANNS Systems](#out-of-core-anns-systems) (9)
    - [Distributed ANNS Systems](#distributed-anns-systems) (11)
    - [Vector Databases & Other Systems](#vector-databases--other-systems) (29)
  - [Architecture](#architecture) (19)
    - [FPGA & In-storage Acceleration](#fpga--in-storage-acceleration) (7)
    - [Domain-specific Accelerators](#domain-specific-accelerators) (12)
  - [Experiments & Analysis](#experiments--analysis) (21)
    - [Benchmarks](#benchmarks) (13)
    - [Workload Characterization](#workload-characterization) (5)
    - [Surveys](#surveys) (3)
<!-- END INDEX -->

<!-- BEGIN NEWS -->
## News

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
<!-- END NEWS -->

## How this list is organized

**Scope.** Approximate nearest neighbor search (ANNS) and vector search papers at
SOSP, OSDI, ASPLOS, SIGMOD, VLDB, MLSys, ISCA, MICRO, HPCA, SC and PPoPP, **from 2025 on**.
RAG and KV-cache papers are included only when vector retrieval is the core of the paper.

**Sub-topics.** Every paper has exactly one:

| Group | Sub-topic | What goes there |
|---|---|---|
| Algorithms | ANNS Indexing Algorithms | Index structures (graph, IVF/clustering, tree, hashing), quantization, index construction, updates and merging, theory |
| | ANNS Search Optimization & Tuning | Query-time techniques that leave the index unchanged: early termination, recall/cost prediction, per-query search budgets, distance-computation pruning, parameter tuning |
| | Filtered ANNS Algorithms | Vector search under attribute, label, range or other predicates |
| | Hybrid Search Algorithms | Vectors combined with other modalities: multi-vector, dense + sparse/keyword, cross-modal |
| Systems | GPU-Accelerated ANNS Systems | Vector search on GPUs, including CPU-GPU co-processing |
| | Out-of-Core ANNS Systems | Indexes beyond DRAM: SSD/disk-resident, tiered or disaggregated memory |
| | Distributed ANNS Systems | Multi-node, RDMA, federated and scale-out search |
| | Vector Databases & Other Systems | Vector DBMSs and DBMS integration, CPU engines, privacy/security, retrieval for RAG and KV caches |
| Architecture | FPGA & In-storage Acceleration | FPGAs and processing inside storage devices (computational SSDs, in-flash/NAND) |
| | Domain-specific Accelerators | Dedicated hardware only: ASICs and processing-in/near-memory (PIM/NDP). GPU work is under Systems |
| Experiments & Analysis | Benchmarks | Benchmark suites and experimental evaluations comparing existing methods ([Experiments & Analysis] papers) |
| | Workload Characterization | In-depth analyses of time/I/O/memory behavior, design-space explorations, characterization on specific hardware |
| | Surveys | Surveys and tutorials |

**Views.** The list below is grouped by sub-topic, then by venue and year. [`papers/by-venue/`](papers/by-venue/) has one page per
conference. The README covers the most recent years (`readme_years` in [`config.yaml`](config.yaml)); older years move to
[`archive/`](archive/) automatically.

**Links.** `[paper]` is the official publication, `[pdf]` a free PDF, `[arXiv]` the preprint, and `[code]` the authors' code
or artifact, where one exists.

**Markers.** *(accepted, to appear)*: the paper is known only from the program or the authors' own statement, not yet from DBLP.
*(auto-added, not yet reviewed)*: the monthly updater added it and a person has not checked its sub-topic yet.

## Coverage notes (last checked 2026-12-03)

- **Checked against DBLP**: SOSP, OSDI, ASPLOS, SIGMOD, VLDB, MLSys 2025–2026; HPCA 2025–2026; SC 2025; PPoPP 2025–2026.
- **Checked from the official programs**: ISCA 2025–2026, MICRO 2025, MICRO 2026 ([program](https://www.microarch.org/micro59/program/)),
  SC 2026 ([technical program](https://sc26.conference-program.com/)), SIGMOD 2027 rounds 1–2 ([accepted papers](https://2027.sigmod.org/sigmod_papers.shtml)).
- **Partial**: SIGMOD 2027 (later rounds still to come), VLDB 2027 / PVLDB vol 20 (issues published so far, from community lists and
  authors' announcements; the PVLDB volume page is read automatically each month).
- **Not decided yet**: ASPLOS 2027 (no vector-search paper among early acceptances), HPCA 2027, PPoPP 2027, MLSys 2027.
- SOSP 2025–2026 and ASPLOS 2026 have no paper whose core is vector search.

## Automatic updates

[`.github/workflows/update.yml`](.github/workflows/update.yml) runs on the 2nd of every month (and on demand from the Actions tab):

1. [`scripts/update.py`](scripts/update.py) collects candidate papers from five kinds of sources:
   - **DBLP**, through [csconf-papers](https://github.com/RealZST/csconf-papers) and the DBLP SPARQL endpoint. This
     includes the last issue of the previous PVLDB volume, which is presented at the following year's VLDB.
   - **Official pages** listed under `official` in `config.yaml`: [SIGMOD's accepted papers](https://2027.sigmod.org/sigmod_papers.shtml),
     the [PVLDB volume page](https://www.vldb.org/pvldb/volumes/20/) (read every run, since PVLDB publishes monthly), and the
     [MICRO](https://www.microarch.org/micro59/program/) and [SC](https://sc26.conference-program.com/) programs.
   - **Community lists** listed under `lists` ([awesome-olap-paper](https://github.com/Wind-Gone/awesome-olap-paper),
     [awesome-vector-ANN-search-papers](https://github.com/SimoneZeng/awesome-vector-ANN-search-papers)), which often list
     new papers weeks before DBLP does.
   - **arXiv** preprints whose comments say they were accepted to one of the venues (including "PVLDB 20(3)"-style comments).
   - Titles are matched across sources even when they differ slightly (a system-name prefix, a typo, a renamed subtitle).
   - Papers already listed get missing links filled in. A paper marked *accepted* gets its official link once DBLP has it, and loses the mark.
   - New papers whose titles clearly match (`keywords.strong` in `config.yaml`) are added with a guessed sub-topic and marked *auto-added*.
   - Weaker matches go to [`data/candidates.md`](data/candidates.md) for a person to accept or dismiss.
   - Papers with an arXiv preprint but no code link get one if the arXiv abstract or comments point to GitHub/GitLab.
   - The [News](#news) section gets bullets for new and newly published papers, and new papers matching
     `news.highlight` in `config.yaml` (architecture venues, accelerators, filtered search) are flagged as 💡 suggested reads.
2. [`scripts/build.py`](scripts/build.py) re-renders this README, the per-venue pages and the archive.
3. The result is committed. If any step fails, an issue is opened.

The updater never deletes a paper.

## Editing the list

All content lives in [`data/papers/<year>.yaml`](data/papers/); news lives in [`data/news.yaml`](data/news.yaml), where hand-written bullets (⭐ highlights, 🧭 structure changes, 📈 trends) are never touched by the updater.
Each paper has one primary `category`; list secondary sub-topics under `also` (e.g. `also: [filtered-algorithm]`) and the
paper gets an "Also in" note plus a pointer from those sub-topics, without being listed twice. Papers carry the month they
were `added`; those from the most recent update get a ![New](https://img.shields.io/badge/New-ff69b4) badge
(`new_badge_updates` in `config.yaml`). To review auto-added papers, fix `category`/`tags` and delete
`auto: true`. To dismiss a candidate for good, add its title to [`data/excluded.txt`](data/excluded.txt). Then run

```sh
pip install -r requirements.txt
python3 scripts/build.py    # re-render README.md, papers/by-venue/, archive/
python3 -m pytest -q        # offline checks of the data and scripts
python3 scripts/update.py   # optional: fetch new papers now (needs network access)
```

Pushing changes under `data/` to `main` also re-renders the pages automatically.

## Paper list

<!-- BEGIN GENERATED -->
**181** papers from 2025 on.

| Venue | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|
| [SOSP](papers/by-venue/SOSP.md) | — | — | — | 0 |
| [OSDI](papers/by-venue/OSDI.md) | 3 | 2 | — | 5 |
| [ASPLOS](papers/by-venue/ASPLOS.md) | 1 | — | — | 1 |
| [SIGMOD](papers/by-venue/SIGMOD.md) | 18 | 44 | 12 | 74 |
| [VLDB](papers/by-venue/VLDB.md) | 27 | 33 | 15 | 75 |
| [MLSys](papers/by-venue/MLSys.md) | — | 3 | — | 3 |
| [ISCA](papers/by-venue/ISCA.md) | 7 | 1 | — | 8 |
| [MICRO](papers/by-venue/MICRO.md) | 2 | 5 | — | 7 |
| [HPCA](papers/by-venue/HPCA.md) | 2 | 1 | — | 3 |
| [SC](papers/by-venue/SC.md) | 2 | 2 | — | 4 |
| [PPoPP](papers/by-venue/PPoPP.md) | 1 | — | — | 1 |

| Sub-topic | 2025 | 2026 | 2027 | Total |
|---|---|---|---|---|
| [Algorithms: ANNS Indexing Algorithms](#anns-indexing-algorithms) | 13 | 17 | 5 | 35 |
| [Algorithms: ANNS Search Optimization & Tuning](#anns-search-optimization--tuning) | 2 | 11 | 2 | 15 |
| [Algorithms: Filtered ANNS Algorithms](#filtered-anns-algorithms) | 8 | 10 | 3 | 21 |
| [Algorithms: Hybrid Search Algorithms](#hybrid-search-algorithms) | 1 | 1 | 4 | 6 |
| [Systems: GPU-Accelerated ANNS Systems](#gpu-accelerated-anns-systems) | 0 | 14 | 1 | 15 |
| [Systems: Out-of-Core ANNS Systems](#out-of-core-anns-systems) | 4 | 4 | 1 | 9 |
| [Systems: Distributed ANNS Systems](#distributed-anns-systems) | 4 | 4 | 3 | 11 |
| [Systems: Vector Databases & Other Systems](#vector-databases--other-systems) | 13 | 9 | 7 | 29 |
| [Architecture: FPGA & In-storage Acceleration](#fpga--in-storage-acceleration) | 4 | 3 | 0 | 7 |
| [Architecture: Domain-specific Accelerators](#domain-specific-accelerators) | 9 | 3 | 0 | 12 |
| [Experiments & Analysis: Benchmarks](#benchmarks) | 3 | 9 | 1 | 13 |
| [Experiments & Analysis: Workload Characterization](#workload-characterization) | 1 | 4 | 0 | 5 |
| [Experiments & Analysis: Surveys](#surveys) | 1 | 2 | 0 | 3 |

### Algorithms

#### ANNS Indexing Algorithms

_Index structures (graph, IVF/clustering, tree, hashing), quantization, index construction, updates and merging, and theory._


**SIGMOD 2027**

- <a name="p-hardware-optimized-quantized-graphs-for-fast-similarity-sear"></a>**Hardware-Optimized Quantized Graphs for Fast Similarity Search** *(accepted, to appear)*<br>Xiao Luo, John Paparrizos `graph` `quantization`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>
- <a name="p-rap-a-redirect-and-patch-framework-for-efficient-dynamic-upd"></a>**RaP: A Redirect-and-Patch Framework for Efficient Dynamic Updates in Graph-Based ANN Indexes** *(accepted, to appear)*<br>Zhoujin Tian, Xi Zhao, Yao Tian, Zhengjun Huang, Xiaofang Zhou `graph` `dynamic`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>
- <a name="p-reverse-neighbor-sliding-and-order-selection-for-efficient-m"></a>**Reverse Neighbor Sliding and Order Selection for Efficient Multi-Proximity Graph Merging** *(accepted, to appear)*<br>Liuchang Jing, Mingyu Yang, Lei Li, Jianbin Qin, Wei Wang [[arXiv]](https://arxiv.org/abs/2602.17099) [[code]](https://github.com/JingLiuchang/hnsw-merge) `graph` `merging`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>

**VLDB 2027**

- <a name="p-camp-hnsw-hardware-topological-co-design-for-ood-robust-anns"></a>![New](https://img.shields.io/badge/New-ff69b4) **CAMP-HNSW: Hardware-Topological Co-Design for OOD-Robust ANNS via Cache Alignment and Targeted Rewiring**<br>Huijun Jin, Sanghyun Park [[paper]](https://www.vldb.org/pvldb/vol20/p438-jin.pdf) [[code]](https://github.com/huijunjin/CAMP-HNSW) `graph` `ood` `cache-aware`
- <a name="p-merit-efficient-in-place-deletion-for-dynamic-graph-based-ap"></a>![New](https://img.shields.io/badge/New-ff69b4) **MERIT: Efficient In-Place Deletion for Dynamic Graph-Based Approximate Nearest Neighbor Indexes** *(accepted, to appear)*<br>Wu et al. [[arXiv]](https://arxiv.org/abs/2607.29173) `dynamic` `graph`<br><sub>VLDB 2027 per awesome-vector-ANN-search-papers; not yet confirmed.</sub>

**SIGMOD 2026**

- <a name="p-efficient-and-robust-out-of-distribution-vector-similarity-s"></a>**Efficient and Robust Out-Of-Distribution Vector Similarity Search with Cross-Distribution Monotonic Graph**<br>Qiang Yue, Mengzhao Wang, Xiaoliang Xu, Cheng Long, Yuxiang Wang, Jiahui Wang [[paper]](https://doi.org/10.1145/3786643) [[code]](https://github.com/Lsyhprum/CDMG) `graph` `ood`
- <a name="p-efficient-approximate-nearest-neighbor-search-via-hemi-spher"></a>**Efficient Approximate Nearest Neighbor Search via Hemi-Sphere Centroids Graph**<br>Runwen Qiu, Jing Tang [[paper]](https://doi.org/10.1145/3769786) [[code]](https://github.com/QiuRunwen/hscg) `graph`
- <a name="p-efficient-vector-index-merging-in-vector-databases"></a>**Efficient Vector Index Merging in Vector Databases**<br>Chenzhe Jin, Yunan Zhang, Jiayi Liu, Jianguo Wang [[paper]](https://doi.org/10.1145/3786645) `merging`
- <a name="p-enhancing-graph-based-approximate-maximum-inner-product-sear"></a>**Enhancing Graph-based Approximate Maximum Inner Product Search via Norm-Adaptive Partitioning**<br>Xi Zhao, Zhoujin Tian, Kai Huang, Yao Tian, Xiaokui Xiao, Bolong Zheng, et al. [[paper]](https://doi.org/10.1145/3802051) `mips` `graph`
- <a name="p-fast-convergent-proximity-graphs-for-approximate-nearest-nei"></a>**Fast-Convergent Proximity Graphs for Approximate Nearest Neighbor Search**<br>Binhong Li, Xiao Yan, Shangqi Lu [[paper]](https://doi.org/10.1145/3786650) [[arXiv]](https://arxiv.org/abs/2510.05975) [[code]](https://github.com/Binglbh/Fast-Convergent-Proximity-Graphs-for-Approximate-Nearest-Neighbor-Search) `graph`
- <a name="p-fgim-a-fast-graph-based-indexes-merging-framework-for-approx"></a>**FGIM: a Fast Graph-based Indexes Merging Framework for Approximate Nearest Neighbor Search**<br>Zekai Wu, Jiabao Jin, Peng Cheng, Xiaoyao Zhong, Lei Chen, Yongxin Tong, et al. [[paper]](https://doi.org/10.1145/3786651) [[arXiv]](https://arxiv.org/abs/2603.21710) `graph` `merging`
- <a name="p-lm-tree-a-hybrid-learned-index-for-similarity-search-in-metr"></a>**LM-Tree: A Hybrid Learned Index for Similarity Search in Metric Spaces**<br>Yaqi Wang, Bin Wang, Rui Zhu, Wenli Sun, Xiaochun Yang [[paper]](https://doi.org/10.1145/3786665) `metric-space` `learned`
- <a name="p-on-efficient-approximate-aggregate-nearest-neighbor-queries-"></a>**On Efficient Approximate Aggregate Nearest Neighbor Queries over Learned Representations**<br>Carrie Wang, Sihem Amer-Yahia, Laks V. S. Lakshmanan, Reynold Cheng [[paper]](https://doi.org/10.1145/3786672) [[arXiv]](https://arxiv.org/abs/2502.18803) [[code]](https://github.com/Carrieww/AQNNs)
- <a name="p-rairs-optimizing-redundant-assignment-and-list-layout-for-iv"></a>**RAIRS: Optimizing Redundant Assignment and List Layout for IVF-Based ANN Search**<br>Zehai Yang, Shimin Chen [[paper]](https://doi.org/10.1145/3786687) [[arXiv]](https://arxiv.org/abs/2601.07183) [[code]](https://github.com/schencoding/rairs) `ivf`
- <a name="p-saq-pushing-the-limits-of-vector-quantization-through-code-a"></a>**SAQ: Pushing the Limits of Vector Quantization through Code Adjustment and Dimension Segmentation**<br>Hui Li, Shiyuan Deng, Xiao Yan, Xiangyu Zhi, James Cheng [[paper]](https://doi.org/10.1145/3769824) [[arXiv]](https://arxiv.org/abs/2509.12086) [[code]](https://github.com/howarlii/SAQ) `quantization`
- <a name="p-taco-data-adaptive-and-query-aware-subspace-collision-for-hi"></a>**TaCo: Data-adaptive and Query-aware Subspace Collision for High-dimensional Approximate Nearest Neighbor Search**<br>Jiuqi Wei, Zhenyu Liao, Ruoyu Han, Quanqing Xu, Chuanhui Yang, Themis Palpanas [[paper]](https://doi.org/10.1145/3802118) [[arXiv]](https://arxiv.org/abs/2603.24919) [[code]](https://github.com/WeiJiuQi/TaCo)

**VLDB 2026**

- <a name="p-a-topology-aware-localized-update-strategy-for-graph-based-a"></a>**A Topology-Aware Localized Update Strategy for Graph-Based ANN Index**<br>Song Yu, Shengyuan Lin, Shufeng Gong, Yongqing Xie, Ruicheng Liu, Yijie Zhou, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p495-yu.pdf) [[code]](https://github.com/iDC-NEU/Greator) `graph` `dynamic`
- <a name="p-conda-a-connectivity-aware-dynamic-index-for-approximate-nea"></a>**CONDA: A Connectivity-Aware Dynamic Index for Approximate Nearest Neighbor Search over Evolving Data**<br>Darae Lee, Min-Soo Kim [[paper]](https://www.vldb.org/pvldb/vol19/p3357-lee.pdf) [[code]](https://github.com/darae-lee/CONDA) `dynamic` `graph`
- <a name="p-hexa-a-disjoint-subgraph-based-indexing-framework-for-approx"></a>**HEXA: A Disjoint-Subgraph-Based Indexing Framework for Approximate Nearest Neighbor Search at Billion Scale**<br>Yifei Xu, Yanyan Shen, Youmin Chen, Linpeng Huang [[paper]](https://www.vldb.org/pvldb/vol19/p2922-shen.pdf) `graph` `billion-scale`
- <a name="p-jhq-johnson-lindenstrauss-enhanced-hierarchical-quantization"></a>**JHQ: Johnson-Lindenstrauss Enhanced Hierarchical Quantization for High-Dimensional Approximate Nearest Neighbor Search**<br>Jiabao Han, Mengxuan Zhang, Goce Trajcevski [[paper]](https://www.vldb.org/pvldb/vol19/p1530-han.pdf) [[code]](https://github.com/ANU-DB-Mengxuan-Group/VLDB26-JHQ) `quantization`
- <a name="p-quantization-meets-projection-a-happy-marriage-for-approxima"></a>**Quantization Meets Projection: A Happy Marriage for Approximate k-Nearest Neighbor Search**<br>Mingyu Yang, Liuchang Jing, Wentao Li, Wei Wang [[paper]](https://www.vldb.org/pvldb/vol19/p1240-yang.pdf) [[code]](https://github.com/mingyu-hkustgz/RESQ) `quantization`
- <a name="p-sparse-neighborhood-graph-based-approximate-nearest-neighbor"></a>**Sparse Neighborhood Graph-Based Approximate Nearest Neighbor Search Revisited: Theoretical Analysis and Optimization**<br>Xinran Ma, Zhaoqi Zhou, Chuan Zhou, Zaijiu Shang, Guoliang Li, Zhiming Ma [[paper]](https://www.vldb.org/pvldb/vol19/p2817-zhou.pdf) [[code]](https://github.com/maxila320/OPT-SNG) `graph` `theory`

**SIGMOD 2025**

- <a name="p-fast-approximate-similarity-join-in-vector-databases"></a>**Fast Approximate Similarity Join in Vector Databases**<br>Jiadong Xie, Jeffrey Xu Yu, Yingfan Liu [[paper]](https://doi.org/10.1145/3725403) `join`
- <a name="p-mirage-anns-mixed-approach-graph-based-indexing-for-approxim"></a>**MIRAGE-ANNS: Mixed Approach Graph-based Indexing for Approximate Nearest Neighbor Search**<br>Sairaj Voruganti, M. Tamer Özsu [[paper]](https://doi.org/10.1145/3725325) `graph`
- <a name="p-practical-and-asymptotically-optimal-quantization-of-high-di"></a>**Practical and Asymptotically Optimal Quantization of High-Dimensional Vectors in Euclidean Space for Approximate Nearest Neighbor Search**<br>Jianyang Gao, Yutong Gou, Yuexuan Xu, Yongyi Yang, Cheng Long, Raymond Chi-Wing Wong [[paper]](https://doi.org/10.1145/3725413) [[arXiv]](https://arxiv.org/abs/2409.09913) [[code]](https://github.com/VectorDB-NTU/Extended-RaBitQ) `quantization`
- <a name="p-subspace-collision-an-efficient-and-accurate-framework-for-h"></a>**Subspace Collision: An Efficient and Accurate Framework for High-dimensional Approximate Nearest Neighbor Search**<br>Jiuqi Wei, Xiaodong Lee, Zhenyu Liao, Themis Palpanas, Botao Peng [[paper]](https://doi.org/10.1145/3709729) [[arXiv]](https://arxiv.org/abs/2411.14754) [[code]](https://github.com/WeiJiuQi/SuCo)
- <a name="p-symphonyqg-towards-symphonious-integration-of-quantization-a"></a>**SymphonyQG: Towards Symphonious Integration of Quantization and Graph for Approximate Nearest Neighbor Search**<br>Yutong Gou, Jianyang Gao, Yuexuan Xu, Cheng Long [[paper]](https://doi.org/10.1145/3709730) [[arXiv]](https://arxiv.org/abs/2411.12229) [[code]](https://github.com/gouyt13/SymphonyQG) `graph` `quantization`

**VLDB 2025**

- <a name="p-accelerating-approximate-nearest-neighbor-search-in-hierarch"></a>**Accelerating Approximate Nearest Neighbor Search in Hierarchical Graphs: Efficient Level Navigation with Shortcuts**<br>Zengyang Gong, Yuxiang Zeng, Lei Chen [[paper]](https://www.vldb.org/pvldb/vol18/p3518-chen.pdf) `graph`
- <a name="p-cracking-vector-search-indexes"></a>**Cracking Vector Search Indexes**<br>Vasilis Mageirakos, Bowen Wu, Gustavo Alonso [[paper]](https://www.vldb.org/pvldb/vol18/p3951-mageirakos.pdf) [[code]](https://github.com/mageirakos/crack-ivf-vldb) `adaptive`
- <a name="p-gti-graph-based-tree-index-with-logarithm-updates-for-neares"></a>**GTI: Graph-based Tree Index with Logarithm Updates for Nearest Neighbor Search in High-Dimensional Spaces**<br>Ruiyao Ma, Yifan Zhu, Baihua Zheng, Lu Chen, Congcong Ge, Yunjun Gao [[paper]](https://www.vldb.org/pvldb/vol18/p986-gao.pdf) [[code]](https://github.com/ZJU-DAILY/GTI-Graph-based-Tree-Index) `dynamic`
- <a name="p-maximum-inner-product-is-query-scaled-nearest-neighbor"></a>**Maximum Inner Product is Query-Scaled Nearest Neighbor**<br>Tingyang Chen, Cong Fu, Kun Wang, Xiangyu Ke, Yunjun Gao, Wenchao Zhou, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p1770-ke.pdf) [[code]](https://github.com/ZJU-DAILY/PSP) `mips`
- <a name="p-not-small-enough-segpq-a-learned-approach-to-compress-produc"></a>**Not Small Enough? SegPQ: A Learned Approach to Compress Product Quantization Codebooks**<br>Qiyu Liu, Yanlin Qi, Siyuan Han, Jingshu Peng, Jin Li, Lei Chen [[paper]](https://www.vldb.org/pvldb/vol18/p3730-liu.pdf) [[code]](https://github.com/qyliu-hkust/segpq) `quantization`
- <a name="p-revisiting-the-index-construction-of-proximity-graph-based-a"></a>**Revisiting the Index Construction of Proximity Graph-Based Approximate Nearest Neighbor Search**<br>Shuo Yang, Jiadong Xie, Yingfan Liu, Jeffrey Xu Yu, Xiyue Gao, Qianru Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p1825-liu.pdf) [[code]](https://github.com/xdyangsh/FastKCNA) `graph`
- <a name="p-wolverine-highly-efficient-monotonic-search-path-repair-for-"></a>**Wolverine: Highly Efficient Monotonic Search Path Repair for Graph-based ANN Index Updates**<br>Dawei Liu, Bolong Zheng, Ziyang Yue, Fuhao Ruan, Xiaofang Zhou, Christian S. Jensen [[paper]](https://www.vldb.org/pvldb/vol18/p2268-zheng.pdf) [[code]](https://github.com/LDW2020/Wolverine) `graph` `dynamic`

**PPoPP 2025**

- <a name="p-panns-enhancing-graph-based-approximate-nearest-neighbor-sea"></a>**PANNS: Enhancing Graph-based Approximate Nearest Neighbor Search through Recency-aware Construction and Parameterized Search**<br>Xizhe Yin, Chao Gao, Zhijia Zhao, et al. [[paper]](https://doi.org/10.1145/3710848.3710867) `graph`

#### ANNS Search Optimization & Tuning

_Query-time techniques that leave the index unchanged, such as early termination, recall/cost prediction, per-query search budgets, distance-computation pruning, and parameter tuning._


**SIGMOD 2027**

- <a name="p-exploiting-structural-properties-for-efficient-constraint-aw"></a>**Exploiting Structural Properties for Efficient Constraint-Aware HNSW Hyperparameter Tuning** *(accepted, to appear)*<br>Geon Choi, Hoeun Lee, Jaeyoung Do [[arXiv]](https://arxiv.org/abs/2607.04630) [[code]](https://github.com/AIDASLab/CHAT) `graph` `tuning`<br><sub>SIGMOD 2027 round 1 (official accepted-papers page).</sub>

**VLDB 2027**

- <a name="p-vader-filtered-vector-search-with-declarative-recall"></a>![New](https://img.shields.io/badge/New-ff69b4) **VADER: Filtered Vector Search with Declarative Recall**<br>Manos Chatzakis, Duo Lu, Helena Caminal, Yannis Chronis, Fatma Özcan, Yannis Papakonstantinou, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p927-chatzakis.pdf) [[arXiv]](https://arxiv.org/abs/2609.38053) `filtered` `early-termination`<br><sub>Also in: Filtered ANNS Algorithms</sub>

**SIGMOD 2026**

- <a name="p-accelerating-high-dimensional-ann-search-via-skipping-redund"></a>**Accelerating High-Dimensional ANN Search via Skipping Redundant Distance Computations**<br>Ziwen Song, Bin Wang, Xiaochun Yang [[paper]](https://doi.org/10.1145/3769753)
- <a name="p-darth-declarative-recall-through-early-termination-for-appro"></a>**DARTH: Declarative Recall Through Early Termination for Approximate Nearest Neighbor Search**<br>Manos Chatzakis, Yannis Papakonstantinou, Themis Palpanas [[paper]](https://doi.org/10.1145/3749160) [[arXiv]](https://arxiv.org/abs/2505.19001) [[code]](https://github.com/MChatzakis/DARTH) `early-termination`
- <a name="p-distribution-aware-exploration-for-adaptive-hnsw-search"></a>**Distribution-Aware Exploration for Adaptive HNSW Search**<br>Chao Zhang, Renée J. Miller [[paper]](https://doi.org/10.1145/3786639) [[arXiv]](https://arxiv.org/abs/2512.06636) [[code]](https://github.com/chaozhang-cs/hnsw-ada-ef) `graph`
- <a name="p-dynamically-detect-and-fix-hardness-for-efficient-approximat"></a>**Dynamically Detect and Fix Hardness for Efficient Approximate Nearest Neighbor Search**<br>Zhiyuan Hua, Qiji Mo, Zebin Yao, Lixiao Cui, Xiaoguang Liu, Gang Wang, et al. [[paper]](https://doi.org/10.1145/3769783) [[code]](https://github.com/yuhuifishash/NGFix) `graph`
- <a name="p-pgtuner-an-efficient-framework-for-automatic-and-transferabl"></a>**PGTuner: An Efficient Framework for Automatic and Transferable Configuration Tuning of Proximity Graphs**<br>Hao Duan, Yitong Song, Bin Yao, Anqi Liang [[paper]](https://doi.org/10.1145/3749179) [[arXiv]](https://arxiv.org/abs/2508.17886) [[code]](https://github.com/hao-duan/PGTuner) `graph` `tuning`
- <a name="p-trim-accelerating-high-dimensional-vector-similarity-search-"></a>**TRIM: Accelerating High-Dimensional Vector Similarity Search with Enhanced Triangle-Inequality-Based Pruning**<br>Yitong Song, Pengcheng Zhang, Chao Gao, Bin Yao, Kai Wang, Zongyuan Wu, et al. [[paper]](https://doi.org/10.1145/3769838) [[code]](https://github.com/petrizhang/TRIM)

**VLDB 2026**

- <a name="p-annie-a-learned-query-cost-estimator-for-graph-based-approxi"></a>**ANNiE: A Learned Query Cost Estimator for Graph-Based Approximate Nearest Neighbor Search**<br>Zeyu Wang, Manos Chatzakis, Qitong Wang, Themis Palpanas, Peng Wang, Wei Wang [[paper]](https://www.vldb.org/pvldb/vol19/p3820-wang.pdf) [[code]](https://github.com/CaucherWang/ANNiE) `graph` `cost-model`
- <a name="p-bbc-improving-large-approximate-nearest-neighbor-search-with"></a>**BBC: Improving Large-𝑘 Approximate Nearest Neighbor Search with a Bucket-based Result Collector**<br>Ziqi Yin, Gao Cong, Kai Zeng, Jinwei Zhu, Bin Cui [[paper]](https://www.vldb.org/pvldb/vol19/p3468-yin.pdf) [[code]](https://github.com/Heisenberg-Yin/BBC) `large-k`
- <a name="p-conann-conformal-approximate-nearest-neighbor-search"></a>**ConANN: Conformal Approximate Nearest Neighbor Search**<br>Sonia Horchidan, Fabian Zeiher, Henrik Boström, Paris Carbone [[paper]](https://www.vldb.org/pvldb/vol19/p29-horchidan.pdf) [[code]](https://github.com/soniahorchidan/conann)
- <a name="p-qbat-model-based-query-budget-autotuner-for-clustering-based"></a>**QBAT: Model-based Query Budget Autotuner for Clustering-based Approximate Nearest Neighbor Search**<br>Jonghyun Bae, Tae Jun Ham, Alan Li, Supawit Chockchowwat, Yannis Papakonstantinou [[paper]](https://www.vldb.org/pvldb/vol19/p3091-chockchowwat.pdf) `ivf` `tuning`

**MLSys 2026**

- <a name="p-when-enough-is-enough-rank-aware-early-termination-for-vecto"></a>**When Enough is Enough: Rank-Aware Early Termination for Vector Search**<br>Jianan Lu, Asaf Cidon, Michael Freedman [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/78834433edc3291f4c6cbbd2759324db-Abstract-Conference.html) [[pdf]](https://proceedings.mlsys.org/paper_files/paper/2026/file/78834433edc3291f4c6cbbd2759324db-Paper-Conference.pdf) `early-termination`

**VLDB 2025**

- <a name="p-cardinality-estimation-for-similarity-search-on-high-dimensi"></a>**Cardinality Estimation for Similarity Search on High-Dimensional Data Objects: The Impact of Reference Objects**<br>Hai Lan, Shixun Huang, Zhifeng Bao, Renata Borovica-Gajic [[paper]](https://www.vldb.org/pvldb/vol18/p544-bao.pdf) [[code]](https://github.com/rmitbggroup/CE4HD)
- <a name="p-efficient-data-aware-distance-comparison-operations-for-high"></a>**Efficient Data-aware Distance Comparison Operations for High-Dimensional Approximate Nearest Neighbor Search**<br>Liwei Deng, Penghao Chen, Ximu Zeng, Tianfu Wang, Yan Zhao, Kai Zheng [[paper]](https://www.vldb.org/pvldb/vol18/p812-zheng.pdf) [[code]](https://github.com/Ur-Eine/DADE)

**Also relevant here:** [Steiner-Hardness](#p-steiner-hardness-a-query-hardness-measure-for-graph-based-an) [VLDB 2025, in Benchmarks]

#### Filtered ANNS Algorithms

_Vector search under attribute, label, range or other structured predicates._


**SIGMOD 2027**

- <a name="p-dynamic-graph-indexing-for-label-filtered-approximate-neares"></a>**Dynamic Graph Indexing for Label-Filtered Approximate Nearest Neighbor Search** *(accepted, to appear)*<br>Mengxu Jiang, Zhi Yang, Fangyuan Zhang, Yin Yang, Sibo Wang `dynamic` `graph`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>
- <a name="p-fast-label-filtering-approximate-nearest-neighbor-search-via"></a>**Fast Label-Filtering Approximate Nearest Neighbor Search via Progressive Label Set Stratification** *(accepted, to appear)*<br>Ziqi Wang, Jingzhe Zhang, Shuo Shen, Wei Hu [[arXiv]](https://arxiv.org/abs/2609.15058)<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>

**VLDB 2027**

- <a name="p-vectormaton-efficient-vector-search-with-pattern-constraints"></a>**VectorMaton: Efficient Vector Search with Pattern Constraints via an Enhanced Suffix Automaton** *(accepted, to appear)*<br>Haoxuan Xie, Siqiang Luo [[arXiv]](https://arxiv.org/abs/2603.01525) [[code]](https://github.com/ForwardStar/VectorMaton)

**SIGMOD 2026**

- <a name="p-beyond-vector-search-querying-with-and-without-predicates"></a>**Beyond Vector Search: Querying With and Without Predicates**<br>Jiadong Xie, Jeffrey Xu Yu, Siyi Teng, Yingfan Liu [[paper]](https://doi.org/10.1145/3769765)
- <a name="p-curator-efficient-vector-search-with-low-selectivity-filters"></a>**Curator: Efficient Vector Search with Low-Selectivity Filters**<br>Yicheng Jin, Yongji Wu, Wenjun Hu, Bruce M. Maggs, Jun Yang, Xiao Zhang, et al. [[paper]](https://doi.org/10.1145/3786635) [[arXiv]](https://arxiv.org/abs/2601.01291) [[code]](https://github.com/hatsu3/curator-v2)
- <a name="p-favor-efficient-filter-agnostic-vector-anns-based-on-selecti"></a>**FAVOR: Efficient Filter-Agnostic Vector ANNS Based on Selectivity-Aware Exclusion Distances**<br>Junjie Song, Yu Liu, Guoyu Hu, Zhongle Xie, Ming Yang, Beng Chin Ooi, et al. [[paper]](https://doi.org/10.1145/3802060) [[arXiv]](https://arxiv.org/abs/2605.07770)
- <a name="p-pathseer-adaptive-neighbor-handling-for-efficient-filtered-a"></a>**PathSeer: Adaptive Neighbor Handling for Efficient Filtered ANN Search**<br>Zhiyue Li, Guangyan Zhang, Ruochun Jin, Bojun Li, Xiaoguang Ren, Wenjing Yang [[paper]](https://doi.org/10.1145/3802098) [[code]](https://github.com/lizhiyuell/PathSeer)
- <a name="p-wow-a-window-to-window-incremental-index-for-range-filtering"></a>**WoW: A Window-to-Window Incremental Index for Range-Filtering Approximate Nearest Neighbor Search**<br>Ziqi Wang, Jingzhe Zhang, Wei Hu [[paper]](https://doi.org/10.1145/3769843) [[arXiv]](https://arxiv.org/abs/2508.18617) [[code]](https://github.com/nju-websoft/WoW)

**VLDB 2026**

- <a name="p-cgif-combining-proximity-graphs-and-inverted-files-for-effic"></a>**CGIF: Combining Proximity Graphs and Inverted Files for Efficient Filtered Vector Search over Arbitrary Predicates**<br>Jiarui Luo, Chaoji Zuo, Dong Deng [[paper]](https://www.vldb.org/pvldb/vol19/p3663-luo.pdf) [[code]](https://github.com/rutgers-db/CGIF)
- <a name="p-elastic-index-selection-for-label-hybrid-aknn-search"></a>**Elastic Index Selection for Label-Hybrid AKNN Search**<br>Mingyu Yang, Wenxuan Xia, Wentao Li, Raymond Chi-Wing Wong, Wei Wang [[paper]](https://www.vldb.org/pvldb/vol19/p617-yang.pdf) [[code]](https://github.com/mingyu-hkustgz/LabelANN)
- <a name="p-gas-a-lightweight-framework-for-filtered-search-over-wide-ta"></a>**GAS: A Lightweight Framework for Filtered Search over Wide-table Vectors**<br>Ziyuan He, Yuxiang Wang, Yu Sun, Zijie Ma, Hui Li, Qian Tao, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p3133-tong.pdf)
- <a name="p-harmonizing-efficiency-and-accuracy-in-filtered-vector-searc"></a>**Harmonizing Efficiency and Accuracy in Filtered Vector Search**<br>Zixiang Zhou, Xuhao Chen [[paper]](https://www.vldb.org/pvldb/vol19/p2059-chen.pdf) [[code]](https://github.com/zhouzixiang2004/BigFANN)<br><sub>The BigFANN paper.</sub>
- <a name="p-rnsg-a-range-aware-graph-index-for-efficient-range-filtered-"></a>**RNSG: A Range-Aware Graph Index for Efficient Range-Filtered Approximate Nearest Neighbor Search**<br>Zhiqiu Zou, Ziqi Yin, Rong-Hua Li, Hongchao Qin, Qiangqiang Dai, Guoren Wang [[paper]](https://www.vldb.org/pvldb/vol19/p2839-zou.pdf) [[code]](https://github.com/fallleaves01/R-NSG)

**SIGMOD 2025**

- <a name="p-digra-a-dynamic-graph-indexing-for-approximate-nearest-neigh"></a>**DIGRA: A Dynamic Graph Indexing for Approximate Nearest Neighbor Search with Range Filter**<br>Mengxu Jiang, Zhi Yang, Fangyuan Zhang, Guanhao Hou, Jieming Shi, Wenchao Zhou, et al. [[paper]](https://doi.org/10.1145/3725399) [[code]](https://github.com/CUHK-DBGroup/DIGRA) `dynamic`
- <a name="p-efficient-dynamic-indexing-for-range-filtered-approximate-ne"></a>**Efficient Dynamic Indexing for Range Filtered Approximate Nearest Neighbor Search**<br>Fangyuan Zhang, Mengxu Jiang, Guanhao Hou, Jieming Shi, Hua Fan, Wenchao Zhou, et al. [[paper]](https://doi.org/10.1145/3725401) [[code]](https://github.com/CUHK-DBGroup/RangePQ) `dynamic`
- <a name="p-irangegraph-improvising-range-dedicated-graphs-for-range-fil"></a>**iRangeGraph: Improvising Range-dedicated Graphs for Range-filtering Nearest Neighbor Search**<br>Yuexuan Xu, Jianyang Gao, Yutong Gou, Cheng Long, Christian S. Jensen [[paper]](https://doi.org/10.1145/3698814) [[arXiv]](https://arxiv.org/abs/2409.02571) [[code]](https://github.com/YuexuanXu7/iRangeGraph)
- <a name="p-navigating-labels-and-vectors-a-unified-approach-to-filtered"></a>**Navigating Labels and Vectors: A Unified Approach to Filtered Approximate Nearest Neighbor Search**<br>Yuzheng Cai, Jiayang Shi, Yizhuo Chen, Weiguo Zheng [[paper]](https://doi.org/10.1145/3698822) [[code]](https://github.com/YZ-Cai/Unified-Navigating-Graph)
- <a name="p-rwalks-random-walks-as-attribute-diffusers-for-filtered-vect"></a>**RWalks: Random Walks as Attribute Diffusers for Filtered Vector Search**<br>Anas Ait Aomar, Karima Echihabi, Marco Arnaboldi, Ioannis Alagiannis, Damien Hilloulin, Manal Cherkaoui [[paper]](https://doi.org/10.1145/3725349) [[code]](https://github.com/AnasAito/rwalks-reproduce-v2)

**VLDB 2025**

- <a name="p-dynamic-range-filtering-approximate-nearest-neighbor-search"></a>**Dynamic Range-Filtering Approximate Nearest Neighbor Search**<br>Zhencan Peng, Miao Qiao, Wenchao Zhou, Feifei Li, Dong Deng [[paper]](https://www.vldb.org/pvldb/vol18/p3256-deng.pdf) [[code]](https://github.com/rutgers-db/DynamicSegmentGraph) `dynamic`
- <a name="p-sieve-effective-filtered-vector-search-with-collection-of-in"></a>**SIEVE: Effective Filtered Vector Search with Collection of Indexes**<br>Zhaoheng Li, Silu Huang, Wei Ding, Yongjoo Park, Jianjun Chen [[paper]](https://www.vldb.org/pvldb/vol18/p4723-li.pdf) [[code]](https://github.com/BillyZhaohengLi/SIEVE-vldb25)
- <a name="p-unify-unified-index-for-range-filtered-approximate-nearest-n"></a>**UNIFY: Unified Index for Range Filtered Approximate Nearest Neighbors Search**<br>Anqi Liang, Pengcheng Zhang, Bin Yao, Zhongpu Chen, Yitong Song, Guangxu Cheng [[paper]](https://www.vldb.org/pvldb/vol18/p1118-yao.pdf) [[code]](https://github.com/sjtu-dbgroup/UNIFY)

**Also relevant here:** [VADER](#p-vader-filtered-vector-search-with-declarative-recall) [VLDB 2027, in ANNS Search Optimization & Tuning]; [An In-Depth Study of Filter-Agnostic Vector Search on…](#p-an-in-depth-study-of-filter-agnostic-vector-search-on-a-post) [SIGMOD 2026, in Workload Characterization]; [Attribute Filtering in Approximate Nearest Neighbor Search: An…](#p-attribute-filtering-in-approximate-nearest-neighbor-search-a) [SIGMOD 2026, in Benchmarks]; [VecBench](#p-vecbench-a-controllable-benchmark-for-filtered-vector-search) [SIGMOD 2026, in Benchmarks]; [VecFlow](#p-vecflow-a-high-performance-vector-data-management-system-for) [SIGMOD 2026, in GPU-Accelerated ANNS Systems]; [An Experimental Evaluation of Hybrid Querying on Vectors](#p-an-experimental-evaluation-of-hybrid-querying-on-vectors) [VLDB 2026, in Benchmarks]; [Revisiting Filtered ANN Benchmarks](#p-revisiting-filtered-ann-benchmarks-a-hardness-controlled-ben) [VLDB 2026, in Benchmarks]; [Filtered Vector Search](#p-filtered-vector-search-state-of-the-art-and-research-challen) [VLDB 2025, in Surveys]; [NaviX](#p-navix-a-native-vector-index-design-for-graph-dbmss-with-robu) [VLDB 2025, in Vector Databases & Other Systems]

#### Hybrid Search Algorithms

_Search that combines vectors with other modalities or representations, such as multi-vector, dense + sparse/keyword, and cross-modal retrieval._


**VLDB 2027**

- <a name="p-coral-cross-modal-vector-retrieval-via-incremental-graph-con"></a>**CORAL: Cross-modal Vector Retrieval via Incremental Graph Construction at Scale**<br>Shixin Wan, Guoyu Hu, Yifan Wu, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p95-wan.pdf) [[arXiv]](https://arxiv.org/abs/2610.11230) `graph` `cross-modal` `dynamic`
- <a name="p-polygraph-an-efficient-multi-vector-index-for-approximate-ne"></a>![New](https://img.shields.io/badge/New-ff69b4) **PolyGraph: An Efficient Multi-Vector Index for Approximate Nearest-Neighbor Search on Multi-Vector Data**<br>Mengtong Xu, James Pan, Guoliang Li [[paper]](https://www.vldb.org/pvldb/vol20/p663-xu.pdf) `multi-vector` `graph`
- <a name="p-prior-free-indexing-for-cross-modal-vector-search"></a>![New](https://img.shields.io/badge/New-ff69b4) **Prior-Free Indexing for Cross-Modal Vector Search**<br>(authors to be filled in) [[paper]](https://www.vldb.org/pvldb/vol20/p581-xie.pdf) `cross-modal` `ood`
- <a name="p-streamplaid-efficient-incremental-indexing-via-monotonic-rad"></a>![New](https://img.shields.io/badge/New-ff69b4) **StreamPLAID: Efficient Incremental Indexing via Monotonic Radius Hierarchical Partitioning for Multi-Vector Retrieval**<br>Chunming Ma, Xujia Li, Quanqing Xu, Chuanhui Yang, Lei Chen [[paper]](https://www.vldb.org/pvldb/vol20/p899-ma.pdf) [[code]](https://github.com/Matthew202209/StreamPLAID) `multi-vector` `dynamic`

**SIGMOD 2026**

- <a name="p-gem-a-native-graph-based-index-for-multi-vector-retrieval"></a>**GEM: A Native Graph-based Index for Multi-Vector Retrieval**<br>Yao Tian, Zhoujin Tian, Xi Zhao, Ruiyuan Zhang, Xiaofang Zhou [[paper]](https://doi.org/10.1145/3802065) [[arXiv]](https://arxiv.org/abs/2603.20336) `multi-vector` `graph`

**SIGMOD 2025**

- <a name="p-deg-efficient-hybrid-vector-search-using-the-dynamic-edge-na"></a>**DEG: Efficient Hybrid Vector Search Using the Dynamic Edge Navigation Graph**<br>Ziqi Yin, Jianyang Gao, Pasquale Balsebre, Gao Cong, Cheng Long [[paper]](https://doi.org/10.1145/3709679) [[arXiv]](https://arxiv.org/abs/2502.07343) [[code]](https://github.com/Heisenberg-Yin/DEG) `hybrid` `graph`

**Also relevant here:** [All-in-One Graph-Based Indexing for Hybrid Search on GPUs](#p-all-in-one-graph-based-indexing-for-hybrid-search-on-gpus) [SIGMOD 2027, in GPU-Accelerated ANNS Systems]; [VecFlow-Chamfer](#p-vecflow-chamfer-a-gpu-based-data-management-system-for-high-) [SIGMOD 2026, in GPU-Accelerated ANNS Systems]; [Balancing the Blend](#p-balancing-the-blend-an-experimental-analysis-of-trade-offs-i) [VLDB 2026, in Benchmarks]; [Nova](#p-nova-a-multi-purpose-vector-engine-for-low-latency-multi-ten) [VLDB 2026, in Vector Databases & Other Systems]

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Systems

#### GPU-Accelerated ANNS Systems

_Vector search systems built on GPUs, including CPU-GPU co-processing._


**SIGMOD 2027**

- <a name="p-all-in-one-graph-based-indexing-for-hybrid-search-on-gpus"></a>**All-in-One Graph-Based Indexing for Hybrid Search on GPUs** *(accepted, to appear)*<br>Zhonggen Li, Yougen Li, Yifan Zhu, Congcong Ge, Guoteng Xu, Yunjun Gao [[arXiv]](https://arxiv.org/abs/2511.00855) `graph` `hybrid`<br><sub>Also in: Hybrid Search Algorithms · SIGMOD 2027 round 2 (official accepted-papers page).</sub>

**OSDI 2026**

- <a name="p-disentangling-graph-dependencies-for-efficient-billion-scale"></a>**Disentangling Graph Dependencies for Efficient Billion-Scale GPU Vector Search**<br>Haoru Zhao, Jingkai He, Jingyao Zeng, Mingkai Dong, Dong Du [[paper]](https://www.usenix.org/conference/osdi26/presentation/zhao) [[pdf]](https://www.usenix.org/system/files/osdi26-zhao.pdf) `graph`<br><sub>Also in: Out-of-Core ANNS Systems</sub>

**SIGMOD 2026**

- <a name="p-cmanns-gpu-accelerated-graph-index-construction-for-anns-via"></a>**CMANNS: GPU-Accelerated Graph Index Construction for ANNS via Compute-Memory Disaggregation**<br>Chengying Huan, Renjie Yao, Shaonan Ma, Rong Gu, Zhengyi Yang, Lizheng Chen, et al. [[paper]](https://doi.org/10.1145/3802027) `graph`
- <a name="p-flashanns-gpu-driven-asynchronous-i-o-pipelining-for-elimina"></a>**FlashANNS: GPU-Driven Asynchronous I/O Pipelining for Eliminating Storage-Compute Bottlenecks in Billion-Scale Similarity Search**<br>Yang Xiao, Mo Sun, Ziyu Song, Bing Tian, Jie Sun, Jie Zhang, et al. [[paper]](https://doi.org/10.1145/3786652) [[code]](https://github.com/Tinkerver/ann_search) `disk`<br><sub>Also in: Out-of-Core ANNS Systems</sub>
- <a name="p-high-throughput-cost-effective-billion-scale-vector-search-w"></a>**High-Throughput, Cost-Effective Billion-Scale Vector Search with a Single GPU**<br>Haodi Jiang, Hao Guo, Minhui Xie, Jiwu Shu, Youyou Lu [[paper]](https://doi.org/10.1145/3769799) [[code]](https://github.com/thustorage/GustANN) `billion-scale`
- <a name="p-scalable-graph-indexing-using-gpus-for-approximate-nearest-n"></a>**Scalable Graph Indexing using GPUs for Approximate Nearest Neighbor Search**<br>Zhonggen Li, Xiangyu Ke, Yifan Zhu, Bocheng Yu, Baihua Zheng, Yunjun Gao [[paper]](https://doi.org/10.1145/3769825) [[arXiv]](https://arxiv.org/abs/2508.08744) [[code]](https://github.com/ZJU-DAILY/Tagore) `graph`
- <a name="p-vecflow-chamfer-a-gpu-based-data-management-system-for-high-"></a>**VecFlow-Chamfer: A GPU-based Data Management System for High-Performance Multi-Vector Search on Superchips**<br>Chenghao Mo, Ben Karsin, Philip Adams, Minjia Zhang [[paper]](https://doi.org/10.1145/3786706) [[code]](https://github.com/Supercomputing-System-AI-Lab/VecFlow) `multi-vector`<br><sub>Also in: Hybrid Search Algorithms</sub>
- <a name="p-vecflow-a-high-performance-vector-data-management-system-for"></a>**VecFlow: A High-Performance Vector Data Management System for Filtered-Search on GPUs**<br>Jingyi Xi, Chenghao Mo, Ben Karsin, Artem M. Chirkin, Mingqin Li, Minjia Zhang [[paper]](https://doi.org/10.1145/3749189) [[arXiv]](https://arxiv.org/abs/2506.00812) [[code]](https://github.com/Supercomputing-System-AI-Lab/VecFlow)<br><sub>Also in: Filtered ANNS Algorithms</sub>

**VLDB 2026**

- <a name="p-gpu-accelerated-anns-quantized-for-speed-built-for-change"></a>**GPU-Accelerated ANNS: Quantized for Speed, Built for Change**<br>Hunter McCoy, Zikun Wang, Prashant Pandey [[paper]](https://www.vldb.org/pvldb/vol19/p3413-pandey.pdf) [[code]](https://github.com/zikunw/jasper) `quantization` `dynamic`
- <a name="p-gpu-native-approximate-nearest-neighbor-search-with-ivf-rabi"></a>**GPU-Native Approximate Nearest Neighbor Search with IVF-RaBitQ: Fast Index Build and Search**<br>Jifan Shi, Jianyang Gao, James Xia, Tamas B. Fehér, Cheng Long [[paper]](https://www.vldb.org/pvldb/vol19/p3454-shi.pdf) [[code]](https://github.com/VectorDB-NTU/cuvs_rabitq) `quantization`
- <a name="p-svfusion-a-cpu-gpu-co-processing-architecture-for-large-scal"></a>**SVFusion: A CPU-GPU Co-Processing Architecture for Large-Scale Real-Time Vector Search**<br>Yuchen Peng, Dingyu Yang, Zhongle Xie, Ji Sun, Lidan Shou, Ke Chen, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p1074-yang.pdf) [[code]](https://github.com/zjuDBxAI/svfusion) `dynamic`

**MLSys 2026**

- <a name="p-telerag-efficient-retrieval-augmented-generation-inference-w"></a>**TeleRAG: Efficient Retrieval-Augmented Generation Inference with Lookahead Retrieval**<br>Chien-Yu Lin, Keisuke Kamahori, Yiyu Liu, Xiaoxiang Shi, Madhav Kashyap, Yile Gu, et al. [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/7fd522b89ac21009b7bbe7560a9a5add-Abstract-Conference.html) [[pdf]](https://proceedings.mlsys.org/paper_files/paper/2026/file/7fd522b89ac21009b7bbe7560a9a5add-Paper-Conference.pdf) [[code]](https://github.com/uw-syfi/TeleRAG) `rag`

**MICRO 2026**

- <a name="p-amg-amx-gpu-cooperative-acceleration-of-billion-scale-anns-v"></a>**AMG: AMX–GPU Cooperative Acceleration of Billion-Scale ANNS via GEMM Reformulation** *(accepted, to appear)*<br>Minho Kim, Houxiang Ji, Hwanjun Lee, Jaeyoung Kang, Sungju Kim, Hyunkyun Shin, et al. `amx` `billion-scale` `cpu-gpu`<br><sub>MICRO 2026 program (Day 1, Nov 2, 2026).</sub>

**HPCA 2026**

- <a name="p-vectorliterag-latency-aware-and-fine-grained-resource-partit"></a>**VectorLiteRAG: Latency-Aware and Fine-Grained Resource Partitioning for Efficient RAG**<br>Junkyum Kim, Divya Mahajan [[paper]](https://doi.org/10.1109/HPCA68181.2026.11408552) [[arXiv]](https://arxiv.org/abs/2504.08930) [[code]](https://github.com/sitar-lab/VectorLiteRAG-AE) `rag` `ivf`

**SC 2026**

- <a name="p-rt-hiss-ray-tracing-accelerated-high-dimensional-vector-simi"></a>**RT-HiSS: Ray Tracing Accelerated High-Dimensional Vector Similarity Searches** *(accepted, to appear)*<br>Revanth Reddy Munugala, Michael Gowanlock `exact-search` `rt-cores`<br><sub>SC26 program, session "Scalable Search and Data Analytics for Scientific Discovery" (Nov 18, 2026).</sub>

#### Out-of-Core ANNS Systems

_Indexes larger than DRAM, kept on SSD or disk, or spread across tiered or disaggregated memory._


**VLDB 2027**

- <a name="p-navis-concurrent-search-and-update-with-low-position-seeking"></a>![New](https://img.shields.io/badge/New-ff69b4) **NAVIS: Concurrent Search and Update with Low Position-Seeking Overhead in On-SSD Graph-Based Vector Search**<br>Jaeyong Song, Hongsun Jang, Changmin Shin, Seongyeon Park, Yong Jae Ryoo, Seo Jin Park, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p481-song.pdf) [[arXiv]](https://arxiv.org/abs/2605.11523) [[code]](https://github.com/AIS-SNU/NAVIS) `disk` `dynamic` `graph`

**OSDI 2026**

- <a name="p-the-clustering-strikes-back-building-cost-effective-and-high"></a>**The Clustering Strikes Back: Building Cost-Effective and High-Performance ANNS at Scale with Helmsman (Operational Systems)**<br>Yuchen Huang, Baiteng Ma, Yiping Sun, Yang Shi, Xiao Chen, Xiaocheng Zhong, et al. [[paper]](https://www.usenix.org/conference/osdi26/presentation/huang-yuchen) [[pdf]](https://www.usenix.org/system/files/osdi26-huang-yuchen.pdf) [[code]](https://github.com/Red-EAD/helmsman) `partition` `disk`

**SIGMOD 2026**

- <a name="p-diskjoin-large-scale-vector-similarity-join-with-ssd"></a>**DiskJoin: Large-scale Vector Similarity Join with SSD**<br>Yanqi Chen, Xiao Yan, Alexandra Meliou, Eric Lo [[paper]](https://doi.org/10.1145/3769780) [[arXiv]](https://arxiv.org/abs/2508.18494) [[code]](https://github.com/iidyc/DiskJoin) `disk` `join`
- <a name="p-efficient-index-layout-and-search-strategy-for-large-scale-h"></a>**Efficient Index Layout and Search Strategy for Large-scale High-dimensional Vector Similarity Search**<br>Weijian Chen, Haotian Liu, Yangshen Deng, Long Xiang, Liang Huang, Bo Tang [[paper]](https://doi.org/10.1145/3802045) [[arXiv]](https://arxiv.org/abs/2602.23342) [[code]](https://github.com/AlayaDB-AI/AlayaLite) `disk`
- <a name="p-gps-revisiting-the-data-layout-for-disk-based-high-dimension"></a>**GPS: Revisiting the Data Layout for Disk-based High-Dimensional Vector Search**<br>Peiqi Yin, Xiao Yan, Qihui Zhou, Hui Li, Xiaolu Li, Meiling Wang, et al. [[paper]](https://doi.org/10.1145/3802069) [[code]](https://github.com/yinpeiqi/Gorgeous) `disk`

**OSDI 2025**

- <a name="p-achieving-low-latency-graph-based-vector-search-via-aligning"></a>**Achieving Low-Latency Graph-Based Vector Search via Aligning Best-First Search Algorithm with SSD**<br>Hao Guo, Youyou Lu [[paper]](https://www.usenix.org/conference/osdi25/presentation/guo) [[pdf]](https://www.usenix.org/system/files/osdi25-guo.pdf) [[code]](https://github.com/thustorage/PipeANN) `disk` `graph`

**SIGMOD 2025**

- <a name="p-micronn-an-on-device-disk-resident-updatable-vector-database"></a>![New](https://img.shields.io/badge/New-ff69b4) **MicroNN: An On-device Disk-resident Updatable Vector Database**<br>Pound et al. [[paper]](https://dl.acm.org/doi/abs/10.1145/3722212.3724444) `on-device` `dynamic` `disk`<br><sub>SIGMOD 2025 Industrial Track (Companion proceedings).</sub>

**VLDB 2025**

- <a name="p-select-edges-wisely-monotonic-path-aware-graph-layout-optimi"></a>**Select Edges Wisely: Monotonic Path Aware Graph Layout Optimization for Disk-based ANN Search**<br>Ziyang Yue, Bolong Zheng, Ling Xu, Kanru Xu, Shuhao Zhang, Yajuan Du, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p4337-zheng.pdf) [[code]](https://github.com/CodenameYZY/MARGO) `disk` `graph`
- <a name="p-turbocharging-vector-databases-using-modern-ssds"></a>**Turbocharging Vector Databases using Modern SSDs**<br>Joobo Shim, Jaewon Oh, Hongchan Roh, Jaeyoung Do, Sang-Won Lee [[paper]](https://www.vldb.org/pvldb/vol18/p4710-do.pdf) [[code]](https://github.com/FlashSQL/io-optimized-pgvector) `disk`

**Also relevant here:** [DiskVecLab](#p-diskveclab-a-deployment-realistic-evaluation-framework-for-d) [VLDB 2027, in Benchmarks]; [Disentangling Graph Dependencies for Efficient Billion-Scale GPU Vector…](#p-disentangling-graph-dependencies-for-efficient-billion-scale) [OSDI 2026, in GPU-Accelerated ANNS Systems]; [FlashANNS](#p-flashanns-gpu-driven-asynchronous-i-o-pipelining-for-elimina) [SIGMOD 2026, in GPU-Accelerated ANNS Systems]; [Disk-Resident Graph ANN Search](#p-disk-resident-graph-ann-search-an-experimental-evaluation) [VLDB 2026, in Benchmarks]; [I/O Optimizations in Graph-Based Disk-Resident Approximate Nearest Neighbor…](#p-i-o-optimizations-in-graph-based-disk-resident-approximate-n) [VLDB 2026, in Workload Characterization]

#### Distributed ANNS Systems

_Multi-node, RDMA, federated and scale-out vector search._


**SIGMOD 2027**

- <a name="p-titan-a-high-throughput-distributed-system-for-approximate-n"></a>**TITAN: A High-Throughput Distributed System for Approximate Nearest Neighbor Search on Large-scale Datasets** *(accepted, to appear)*<br>Ziyi Li, Angjun Lin, Yuhao Lin, Quanqing Xu, Ruixuan Zhang, Yuanyuan Zhu, et al.<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>

**VLDB 2027**

- <a name="p-alloy-fault-tolerant-ann-search-at-near-zero-storage-overhea"></a>![New](https://img.shields.io/badge/New-ff69b4) **Alloy: Fault-Tolerant ANN Search at Near-Zero Storage Overhead via Redundancy Unification**<br>(authors to be filled in) [[paper]](https://www.vldb.org/pvldb/vol20/p496-bi.pdf) `fault-tolerance`<br><sub>Sub-topic guessed from the title; no abstract found yet.</sub>
- <a name="p-sparsepath-efficient-search-and-updates-for-distributed-in-m"></a>![New](https://img.shields.io/badge/New-ff69b4) **SparsePath: Efficient Search and Updates for Distributed In-Memory Graph-Based ANNS**<br>Wonseok Oh, Woojin Seong, Youngsok Kim, Joonsung Kim [[paper]](https://www.vldb.org/pvldb/vol20/p770-oh.pdf) [[code]](https://github.com/CISA-SKKU/SparsePath) `rdma` `dynamic` `graph`

**SIGMOD 2026**

- <a name="p-cotra-towards-efficient-and-scalable-distributed-vector-sear"></a>**CoTra: Towards Efficient and Scalable Distributed Vector Search with RDMA**<br>Xiangyu Zhi, Meng Chen, Xiao Yan, Baotong Lu, Hui Li, Qianxi Zhang, et al. [[paper]](https://doi.org/10.1145/3786634) [[arXiv]](https://arxiv.org/abs/2507.06653) [[code]](https://github.com/xiangyuzhi/CoTra) `rdma`
- <a name="p-harmony-a-scalable-distributed-vector-database-for-high-thro"></a>**HARMONY: A Scalable Distributed Vector Database for High-Throughput Approximate Nearest Neighbor Search**<br>Qian Xu, Feng Zhang, Chengxi Li, Lei Cao, Zheng Chen, Jidong Zhai, et al. [[paper]](https://doi.org/10.1145/3749167) [[arXiv]](https://arxiv.org/abs/2506.14707) [[code]](https://github.com/xuqianmamba/Harmony)

**VLDB 2026**

- <a name="p-fedbridge-a-federated-query-engine-over-embedding-heterogene"></a>**FedBridge: A Federated Query Engine over Embedding-Heterogeneous Vector Databases**<br>Yuxiang Wang, Ruixi Hu, Ziyuan He, Zhilin Liang, Xinyu Zhao, Yongxin Tong [[paper]](https://www.vldb.org/pvldb/vol19/p4498-tong.pdf) [[code]](https://github.com/Roy-buaa/FedBridge) `federated`
- <a name="p-red-anns-a-rdma-enabled-distributed-framework-for-graph-base"></a>**RED-ANNS: A RDMA-Enabled Distributed Framework for Graph-Based Approximate Nearest Neighbor Search**<br>Yue Chen, Kai Zhang, Sipeng Chen, Shihai Xiao, Xiaomin Zou, Ren Ren, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p399-chen.pdf) [[code]](https://github.com/cheenyuee/RED-ANNS) `rdma` `graph`

**VLDB 2025**

- <a name="p-hakes-scalable-vector-database-for-embedding-search-service"></a>**HAKES: Scalable Vector Database for Embedding Search Service**<br>Guoyu Hu, Shaofeng Cai, Tien Tuan Anh Dinh, Zhongle Xie, Cong Yue, Gang Chen, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p3049-ooi.pdf) [[code]](https://github.com/nusdbsystem/HAKES)
- <a name="p-unleashing-graph-partitioning-for-large-scale-nearest-neighb"></a>**Unleashing Graph Partitioning for Large-Scale Nearest Neighbor Search**<br>Lars Gottesbüren, Laxman Dhulipala, Rajesh Jayaram, Jakub Lacki [[paper]](https://www.vldb.org/pvldb/vol18/p1649-gottesbueren.pdf) [[code]](https://github.com/larsgottesbueren/gp-ann) `partition`
- <a name="p-vstream-a-distributed-streaming-vector-search-system"></a>**VStream: A Distributed Streaming Vector Search System**<br>Shenghao Gong, Haobo Sun, Ziquan Fang, Liu Liu, Lu Chen, Yunjun Gao [[paper]](https://www.vldb.org/pvldb/vol18/p1593-gao.pdf) [[code]](https://github.com/ZJU-DAILY/VStream) `dynamic`

**ISCA 2025**

- <a name="p-hermes-algorithm-system-co-design-for-efficient-retrieval-au"></a>**Hermes: Algorithm-System Co-design for Efficient Retrieval-Augmented Generation At-Scale**<br>Michael Shen, Muhammad Umar, Kiwan Maeng, et al. [[paper]](https://pure.psu.edu/en/publications/hermes-algorithm-system-co-design-for-efficient-retrieval-augment/) [[code]](https://github.com/S4AI-CornellTech/Hermes) `rag`

#### Vector Databases & Other Systems

_Vector databases and DBMS integration, CPU-efficient engines, privacy and security, and retrieval systems for RAG and KV caches._


**SIGMOD 2027**

- <a name="p-amora-communication-efficient-private-approximate-nearest-ne"></a>**Amora: Communication-Efficient Private Approximate Nearest Neighbors Search** *(accepted, to appear)*<br>Qiuhao Wang, Zuowei Chen, Xu Yang, Saiyu Qi, Yong Qi [[code]](https://github.com/meander-wqh/Amora) `privacy`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>
- <a name="p-catching-inconsistencies-in-vector-similarity-retrieval"></a>**Catching Inconsistencies in Vector Similarity Retrieval** *(accepted, to appear)*<br>Zixiao Huang, Ruochun Jin, Haotian Wang, Meng Zhang, Yuhua Tang `testing` `vector-db`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>
- <a name="p-metric-algebra-embedding-independence-in-vector-databases"></a>**Metric Algebra: Embedding-Independence in Vector Databases** *(accepted, to appear)*<br>Tianjian Yang, Yang Cao, Beining Yang, Ziying Chen, Tiejun Ma `embedding-models`<br><sub>SIGMOD 2027 round 1 (official accepted-papers page).</sub>
- <a name="p-phantom-neighbors-information-leakage-and-its-prevention-in-"></a>**Phantom Neighbors: Information Leakage and Its Prevention in Access-Controlled Vector Databases** *(accepted, to appear)*<br>Yizheng Zhao `privacy` `access-control`<br><sub>SIGMOD 2027 round 2 (official accepted-papers page).</sub>

**VLDB 2027**

- <a name="p-can-you-trust-the-vectors-in-your-vector-database-black-hole"></a>**Can You Trust the Vectors in Your Vector Database? Black-Hole Attack from Embedding Space Defects**<br>Hanxi Li, Jiale Lao, Zhengmao Ye, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p31-li.pdf) [[arXiv]](https://arxiv.org/abs/2604.05480) [[code]](https://github.com/hanxi19/Black_Hole_Attack_for_Vector_Database) `security` `hubness`
- <a name="p-federated-vector-retrieval-across-heterogeneous-vectordbs"></a>![New](https://img.shields.io/badge/New-ff69b4) **Federated Vector Retrieval across Heterogeneous VectorDBs**<br>Mintaek Lim, Sieun Hyeon, Geon Choi, Jaeyoung Do [[paper]](https://www.vldb.org/pvldb/vol20/p912-lim.pdf) [[arXiv]](https://arxiv.org/abs/2611.01514) [[code]](https://github.com/AIDASLab/HVMap) `embedding-models` `federated`
- <a name="p-hnsecw-a-logarithmic-time-mpc-protocol-for-approximate-neare"></a>**HNSecW: A Logarithmic-Time MPC Protocol for Approximate Nearest Neighbor Search**<br>Fahong Zhang, Weijie Jin, Lixu Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p284-zhang.pdf) `privacy` `mpc` `graph`

**SIGMOD 2026**

- <a name="p-honeybee-efficient-role-based-access-control-for-vector-data"></a>**HONEYBEE: Efficient Role-based Access Control for Vector Databases via Dynamic Partitioning**<br>Hongbin Zhong, Matthew Lentz, Nina Narodytska, Adriana Szekeres, Kexin Rong [[paper]](https://doi.org/10.1145/3786625) [[arXiv]](https://arxiv.org/abs/2505.01538) [[code]](https://github.com/rjzhb/VectorSearch-RBAC) `privacy` `access-control`
- <a name="p-integrating-vector-databases-across-embedding-models"></a>**Integrating Vector Databases across Embedding Models**<br>Beining Yang, Yang Cao, Yang Ren [[paper]](https://doi.org/10.1145/3769803) `embedding-models`

**VLDB 2026**

- <a name="p-aker-density-aware-approximate-caching-for-vector-search"></a>**Aker: Density-Aware Approximate Caching for Vector Search**<br>Sukjoon Oh, Minki Kang, Dohyun Kim, Baotong Lu, Jing Liu, Qianxi Zhang, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p2727-oh.pdf) [[code]](https://github.com/sjoon-oh/Aker) `caching`
- <a name="p-nova-a-multi-purpose-vector-engine-for-low-latency-multi-ten"></a>**Nova: A Multi-Purpose Vector Engine for Low-Latency, Multi-Tenant, and Cross-Table Hybrid Retrieval**<br>Dechuang Chen, Bing Chen, Jianwei Lu, Zhiwei Wu, Zeyu Yang, Qiang Gu, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p4453-zhou.pdf) `hybrid` `vector-db`<br><sub>Also in: Hybrid Search Algorithms</sub>
- <a name="p-retroinfer-a-vector-storage-engine-for-scalable-long-context"></a>**RetroInfer: A Vector Storage Engine for Scalable Long-Context LLM Inference**<br>Yaoqi Chen, Jinkai Zhang, Baotong Lu, Qianxi Zhang, Chengruidong Zhang, Jing Liu, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p1016-lu.pdf) [[code]](https://github.com/microsoft/RetrievalAttention) `kvcache`
- <a name="p-sql-native-vector-search-at-billion-scale-in-presto"></a>**SQL-Native Vector Search at Billion Scale in Presto**<br>Zhichen Xu, Ge Gao, Ke Wang, Aakash Deep, Junjie Qi, Jort Gemmeke, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p4182-xu.pdf) `vector-db`
- <a name="p-tenginedb-v-an-olap-native-vector-search-system-for-large-wo"></a>**TEngineDB-V: An OLAP-Native Vector Search System for Large-𝑘 Workloads at Tencent**<br>Xufei Wu, Pengcheng Zhang, Yitong Song, Xiaobo Zhang, Anqi Liang, Kai Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p3955-zhou.pdf) `vector-db`
- <a name="p-v3db-audit-on-demand-zero-knowledge-proofs-for-verifiable-ve"></a>**V3DB: Audit-on-Demand Zero-Knowledge Proofs for Verifiable Vector Search over Committed Snapshots**<br>Zipeng Qiu, Wenjie Qu, Jiaheng Zhang, Binhang Yuan [[paper]](https://www.vldb.org/pvldb/vol19/p2604-qiu.pdf) [[code]](https://github.com/TabibitoQZP/zk-IVF-PQ) `zkp` `verifiable`

**MLSys 2026**

- <a name="p-leann-a-low-storage-overhead-vector-index"></a>**LEANN: A Low-Storage Overhead Vector Index**<br>Yichuan Wang, Zhifei Li, Shu Liu, Yongji Wu, Ziming Mao, Yilong Zhao, et al. [[paper]](https://proceedings.mlsys.org/paper_files/paper/2026/hash/e27ea0cd50b798ff8942caf9203f0992-Abstract-Conference.html) [[pdf]](https://proceedings.mlsys.org/paper_files/paper/2026/file/e27ea0cd50b798ff8942caf9203f0992-Paper-Conference.pdf) [[code]](https://github.com/yichuan-w/LEANN) `storage` `graph`

**OSDI 2025**

- <a name="p-compass-encrypted-semantic-search-with-high-accuracy"></a>**Compass: Encrypted Semantic Search with High Accuracy**<br>Jinhao Zhu, Liana Patel, Matei Zaharia, Raluca Ada Popa [[paper]](https://www.usenix.org/conference/osdi25/presentation/zhu-jinhao) [[pdf]](https://www.usenix.org/system/files/osdi25-zhu-jinhao.pdf) [[code]](https://github.com/Clive2312/compass) `privacy`
- <a name="p-quake-adaptive-indexing-for-vector-search"></a>**Quake: Adaptive Indexing for Vector Search**<br>Jason Mohoney, Devesh Sarda, Mengze Tang, Shihabur Rahman Chowdhury, Anil Pacaci, Ihab F. Ilyas, et al. [[paper]](https://www.usenix.org/conference/osdi25/presentation/mohoney) [[pdf]](https://www.usenix.org/system/files/osdi25-mohoney.pdf) [[code]](https://github.com/marius-team/quake) `dynamic` `partition`

**SIGMOD 2025**

- <a name="p-accelerating-graph-indexing-for-anns-on-modern-cpus"></a>**Accelerating Graph Indexing for ANNS on Modern CPUs**<br>Mengzhao Wang, Haotian Wu, Xiangyu Ke, Yunjun Gao, Yifan Zhu, Wenchao Zhou [[paper]](https://doi.org/10.1145/3725260) [[arXiv]](https://arxiv.org/abs/2502.18113) [[code]](https://github.com/ZJU-DAILY/HNSW-Flash) `graph` `cpu`
- <a name="p-pdx-a-data-layout-for-vector-similarity-search"></a>**PDX: A Data Layout for Vector Similarity Search**<br>Leonardo Kuffó, Elena Krippner, Peter Boncz [[paper]](https://doi.org/10.1145/3725333) [[arXiv]](https://arxiv.org/abs/2503.04422) [[code]](https://github.com/cwida/PDX) `layout`
- <a name="p-pqcache-product-quantization-based-kvcache-for-long-context-"></a>**PQCache: Product Quantization-based KVCache for Long Context LLM Inference**<br>Hailin Zhang, Xiaodong Ji, Yilin Chen, Fangcheng Fu, Xupeng Miao, Xiaonan Nie, et al. [[paper]](https://doi.org/10.1145/3725338) [[arXiv]](https://arxiv.org/abs/2407.12820) [[code]](https://github.com/HugoZHL/PQCache) `kvcache` `quantization`
- <a name="p-tigervector-supporting-vector-search-in-graph-databases-for-"></a>![New](https://img.shields.io/badge/New-ff69b4) **TigerVector: Supporting Vector Search in Graph Databases for Advanced RAGs**<br>Shige Liu, Zhifang Zeng, Li Chen, Adil Ainihaer, Arun Ramasami, Songting Chen, et al. [[paper]](https://doi.org/10.1145/3722212.3724456) [[arXiv]](https://arxiv.org/abs/2501.11216) `graph-dbms` `filtered` `rag`<br><sub>SIGMOD 2025 Industrial Track (Companion proceedings).</sub>
- <a name="p-tribase-a-vector-data-query-engine-for-reliable-and-lossless"></a>**Tribase: A Vector Data Query Engine for Reliable and Lossless Pruning Compression using Triangle Inequalities**<br>Qian Xu, Juan Yang, Feng Zhang, Junda Pan, Kang Chen, Youren Shen, et al. [[paper]](https://doi.org/10.1145/3709743) [[code]](https://github.com/xuqianmamba/Tribase)

**VLDB 2025**

- <a name="p-cost-effective-low-latency-vector-search-with-azure-cosmos-d"></a>**Cost-Effective, Low Latency Vector Search with Azure Cosmos DB**<br>Nitish Upreti, Harsha Vardhan Simhadri, Hari Sudan Sundar, Krishnan Sundaram, Samer Boshra, Balachandar Perumalswamy, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p5166-upreti.pdf) `vector-db` `cloud`
- <a name="p-fedvse-a-privacy-preserving-and-efficient-vector-search-engi"></a>**FedVSE: A Privacy-Preserving and Efficient Vector Search Engine for Federated Databases**<br>Zeheng Fan, Yuxiang Zeng, Zhuanglin Zheng, Yongxin Tong [[paper]](https://www.vldb.org/pvldb/vol18/p5371-tong.pdf) `privacy` `federated`
- <a name="p-gaussdb-vector-a-large-scale-persistent-real-time-vector-dat"></a>**GaussDB-Vector: A Large-Scale Persistent Real-Time Vector Database for LLM Applications**<br>Guoliang Li, Ji Sun, James Pan, Jiang Wang, Yongqing Xie, Ruicheng Liu, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p4951-sun.pdf) `vector-db`
- <a name="p-navix-a-native-vector-index-design-for-graph-dbmss-with-robu"></a>**NaviX: A Native Vector Index Design for Graph DBMSs With Robust Predicate-Agnostic Search Performance**<br>Gaurav Sehgal, Semih Salihoglu [[paper]](https://www.vldb.org/pvldb/vol18/p4438-sehgal.pdf) [[code]](https://github.com/gaurav8297/kuzu) `filtered` `graph-dbms`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-vsag-an-optimized-search-framework-for-graph-based-approxima"></a>**VSAG: An Optimized Search Framework for Graph-based Approximate Nearest Neighbor Search**<br>Xiaoyao Zhong, Haotian Li, Jiabao Jin, Mingyu Yang, Deming Chu, Xiangyu Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p5017-cheng.pdf) [[code]](https://github.com/antgroup/vsag) `graph`

**ISCA 2025**

- <a name="p-rago-systematic-performance-optimization-for-retrieval-augme"></a>**RAGO: Systematic Performance Optimization for Retrieval-Augmented Generation Serving**<br>Wenqi Jiang, Suvinay Subramanian, Cat Graves, et al. [[paper]](https://doi.org/10.1145/3695053.3731093) [[arXiv]](https://arxiv.org/abs/2503.14649) [[code]](https://github.com/google/rago) `rag`

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Architecture

#### FPGA & In-storage Acceleration

_Vector search on FPGAs and inside storage devices (computational SSDs, in-flash/NAND processing)._


**MICRO 2026**

- <a name="p-d-nova-in-storage-retrieval-accelerator-via-dual-bound-3d-na"></a>**D-NOVA: In-Storage Retrieval Accelerator via Dual-Bound 3D NAND-Optimized Similarity Search with Vector Adaptation** *(accepted, to appear)*<br>Chang Eun Song, Sumukh Pinge, Tianqi Zhang, Sung Eun Kim, Tajana Rosing, Mingu Kang [[arXiv]](https://arxiv.org/abs/2607.17538) `in-storage` `in-flash` `ivf` `rag`<br><sub>MICRO 2026 program (Day 3, Nov 4, 2026).</sub>
- <a name="p-nif-hybrid-in-flash-and-in-storage-acceleration-for-approxim"></a>**NiF: Hybrid In-Flash and In-Storage Acceleration for Approximate Nearest Neighbor Search** *(accepted, to appear)*<br>Myoungjun Chun, Jaeyong Lee, Gwuiin Kim, Minhyeong Kim, Inhyuk Choi, Myungsuk Kim, et al. `in-storage` `in-flash`<br><sub>MICRO 2026 program (Day 2, Nov 3, 2026).</sub>
- <a name="p-wiflash-wordline-parallel-approximate-nearest-neighbor-searc"></a>**WiFlash: Wordline-Parallel Approximate Nearest Neighbor Search Inside Flash Cell Array** *(accepted, to appear)*<br>Hyunjin Kim, Juchan Lee, Inseong Choi, Jinho Lee, Jae-Joon Kim `in-flash`<br><sub>MICRO 2026 program (Day 3, Nov 4, 2026).</sub>

**VLDB 2025**

- <a name="p-chameleon-a-heterogeneous-and-disaggregated-accelerator-syst"></a>**Chameleon: a Heterogeneous and Disaggregated Accelerator System for Retrieval-Augmented Language Models**<br>Wenqi Jiang, Marco Zeller, Roger Waleffe, Torsten Hoefler, Gustavo Alonso [[paper]](https://www.vldb.org/pvldb/vol18/p42-jiang.pdf) [[code]](https://github.com/WenqiJiang/Chameleon) `rag` `disaggregated`
- <a name="p-fast-graph-vector-search-via-hardware-acceleration-and-delay"></a>**Fast Graph Vector Search via Hardware Acceleration and Delayed-Synchronization Traversal**<br>Wenqi Jiang, Hang Hu, Torsten Hoefler, Gustavo Alonso [[paper]](https://www.vldb.org/pvldb/vol18/p3797-jiang.pdf) [[code]](https://github.com/fpgasystems/Falcon-accelerate-graph-vector-search) `fpga` `graph`

**ISCA 2025**

- <a name="p-in-storage-acceleration-of-retrieval-augmented-generation-as"></a>**In-Storage Acceleration of Retrieval Augmented Generation as a Service**<br>Rohan Mahapatra, Harsha Santhanam, Christopher Priebe, et al. [[paper]](https://doi.org/10.1145/3695053.3731032) `in-storage` `rag`
- <a name="p-reis-a-high-performance-and-energy-efficient-retrieval-syste"></a>**REIS: A High-Performance and Energy-Efficient Retrieval System with In-Storage Processing**<br>Kangqi Chen, Andreas Kosmas Kakolyris, Rakesh Nadig, Manos Frouzakis, et al. [[arXiv]](https://arxiv.org/abs/2506.16444) `in-storage` `ivf` `rag`

#### Domain-specific Accelerators

_ASICs and processing-in/near-memory (PIM/NDP) designs. GPU software belongs under Systems._


**ISCA 2026**

- <a name="p-naszip-software-and-hardware-co-design-to-accelerate-approxi"></a>**NasZip: Software and Hardware Co-design to Accelerate Approximate Nearest Neighbor Search with DIMM-based Near-Data Processing**<br>Cheng Zou, S. Yang, C. Nie, et al. [[paper]](https://doi.org/10.1109/ISCA66397.2026.00105) [[arXiv]](https://arxiv.org/abs/2605.21952) [[code]](https://github.com/Intelligent-Computing-Research-Group/NasZip) `near-memory` `early-termination` `graph`

**MICRO 2026**

- <a name="p-mfnns-a-multiplier-free-near-memory-accelerator-for-graph-ba"></a>**MFNNS: A Multiplier-Free Near-Memory Accelerator for Graph-based ANNS** *(accepted, to appear)*<br>Rui Meng, Yonghao Chen, Jiaxiang Zou, Jingyu Guo, Chenyu Zhang, Xinyu Chen `near-memory` `graph`<br><sub>MICRO 2026 program (Day 3, Nov 4, 2026).</sub>

**SC 2026**

- <a name="p-pimcqg-co-designing-billion-scale-graph-based-approximate-ne"></a>**PIMCQG: Co-Designing Billion-Scale Graph-Based Approximate Nearest Neighbor Search for Processing-in-Memory** *(accepted, to appear)*<br>Sitian Chen, Yusen Li, Yao Chen, Minwen Deng, Jintao Meng, Amelie Chi Zhou [[arXiv]](https://arxiv.org/abs/2605.25522) [[code]](https://github.com/steam009/PIMCQG) `pim` `graph` `quantization` `billion-scale`<br><sub>SC26 program, session "Specialized Acceleration and Services for Emerging HPC Workloads" (Nov 19, 2026).</sub>

**ASPLOS 2025**

- <a name="p-accelerating-retrieval-augmented-generation"></a>**Accelerating Retrieval-Augmented Generation**<br>Derrick Quinn, Mohammad Nouri, Neel Patel, John Salihu, Alireza Salemi, Sukhan Lee, et al. [[paper]](https://doi.org/10.1145/3669940.3707264) [[arXiv]](https://arxiv.org/abs/2412.15246) [[code]](https://github.com/architecture-research-group/iks_simulator) `rag` `near-memory`

**ISCA 2025**

- <a name="p-ansmet-approximate-nearest-neighbor-search-with-near-memory-"></a>**ANSMET: Approximate Nearest Neighbor Search with Near-Memory Processing and Hybrid Early Termination**<br>Yiwei Li, Yuxin Jin, Boyu Tian, et al. [[paper]](https://doi.org/10.1145/3695053.3731013) [[pdf]](https://people.iiis.tsinghua.edu.cn/~gaomy/pubs/ansmet.isca25.pdf) [[code]](https://github.com/tsinghua-ideal/ANSMET) `near-memory` `early-termination`
- <a name="p-drex-accurate-and-scalable-dense-retrieval-acceleration-via-"></a>**DReX: Accurate and Scalable Dense Retrieval Acceleration via Algorithmic-Hardware Codesign**<br>Derrick Quinn, E. Ezgi Yücel, Martin Prammer, et al. [[paper]](https://par.nsf.gov/biblio/10634219) `near-memory` `rag`
- <a name="p-heterrag-heterogeneous-processing-in-memory-acceleration-for"></a>**HeterRAG: Heterogeneous Processing-in-Memory Acceleration for Retrieval-augmented Generation**<br>Chaoqiang Liu, Haifeng Liu, Dan Chen, et al. `pim` `rag`

**MICRO 2025**

- <a name="p-accelerating-retrieval-augmented-language-model-via-pim-and-"></a>**Accelerating Retrieval Augmented Language Model via PIM and PNM Integration**<br>Je-Woo Jang, Junyong Oh, et al. [[paper]](https://doi.org/10.1145/3725843.3756020) `pim` `near-memory` `ivf` `quantization` `rag`

**HPCA 2025**

- <a name="p-acceles-accelerating-top-k-spmv-for-embedding-similarity-via"></a>**AccelES: Accelerating Top-K SpMV for Embedding Similarity via Low-bit Pruning**<br>Jiaqi Zhai, Xuanhua Shi, Kaiyi Huang, et al. [[paper]](https://doi.org/10.1109/HPCA61900.2025.00077) `exact-search` `sparse`<br><sub>Exact (not approximate) top-K embedding similarity search; adjacent to ANNS.</sub>
- <a name="p-neuvsa-a-unified-and-efficient-accelerator-for-neural-vector"></a>**NeuVSA: A Unified and Efficient Accelerator for Neural Vector Search**<br>Ziming Yuan, Lei Dai, Wen Li, et al. [[paper]](https://doi.org/10.1109/HPCA61900.2025.00065) `quantization` `learned`

**SC 2025**

- <a name="p-drim-ann-an-approximate-nearest-neighbor-search-engine-based"></a>**DRIM-ANN: An Approximate Nearest Neighbor Search Engine based on Commercial DRAM-PIMs**<br>Mingkai Chen, Tianhua Han, Cheng Liu, et al. [[paper]](https://doi.org/10.1145/3712285.3759801) [[arXiv]](https://arxiv.org/abs/2410.15621) [[code]](https://github.com/KMC20/DRIM-ANN) `pim` `ivf` `quantization`
- <a name="p-upanns-enhancing-billion-scale-anns-efficiency-with-real-wor"></a>**UpANNS: Enhancing Billion-Scale ANNS Efficiency with Real-World PIM Architecture**<br>Sitian Chen, Amelie Chi Zhou, Yucheng Shi, et al. [[paper]](https://doi.org/10.1145/3712285.3759777) [[arXiv]](https://arxiv.org/abs/2410.23805) [[code]](https://github.com/steam009/UpANNS) `pim` `ivf` `quantization` `billion-scale`

<div align="right"><a href="#readme-index">↑ Back to index</a></div>

### Experiments & Analysis

#### Benchmarks

_Benchmark suites and frameworks, and experimental evaluations that compare existing methods._


**VLDB 2027**

- <a name="p-diskveclab-a-deployment-realistic-evaluation-framework-for-d"></a>**DiskVecLab: A Deployment-Realistic Evaluation Framework for Disk-Based Vector Search** *(accepted, to appear)*<br>Yuxiang Wang, Yongxin Tong, Shuyuan Li, et al. [[code]](https://github.com/alibaba/DiskVecLab) `disk`<br><sub>Also in: Out-of-Core ANNS Systems</sub>

**SIGMOD 2026**

- <a name="p-attribute-filtering-in-approximate-nearest-neighbor-search-a"></a>**Attribute Filtering in Approximate Nearest Neighbor Search: An In-depth Experimental Study**<br>Mocheng Li, Xiao Yan, Baotong Lu, Yue Zhang, James Cheng, Chenhao Ma [[paper]](https://doi.org/10.1145/3769763) [[arXiv]](https://arxiv.org/abs/2508.16263) [[code]](https://github.com/lmccccc/FANNBench) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-candor-bench-benchmarking-in-memory-continuous-anns-under-dy"></a>**CANDOR-Bench: Benchmarking In-Memory Continuous ANNS under Dynamic Open-World Streams [Experiments & Analysis]**<br>Mingqi Wang, Junyao Dong, Zhuoyan Wu, Jun Liu, Ruicheng Zhang, Jianjun Zhao, et al. [[paper]](https://doi.org/10.1145/3786630) [[code]](https://github.com/DataSysResearch/CANDOR-Bench) `dynamic`
- <a name="p-reveal-hidden-pitfalls-and-navigate-next-generation-of-vecto"></a>**Reveal Hidden Pitfalls and Navigate Next Generation of Vector Similarity Search from Task-Centric Views: [Experiments & Analysis]**<br>Tingyang Chen, Cong Fu, Jiahua Wu, Haotian Wu, Hua Fan, Xiangyu Ke, et al. [[paper]](https://doi.org/10.1145/3786690) [[arXiv]](https://arxiv.org/abs/2512.12980) [[code]](https://github.com/ZJU-DAILY/Iceberg)
- <a name="p-vecbench-a-controllable-benchmark-for-filtered-vector-search"></a>**VecBench: A Controllable Benchmark for Filtered Vector Search: [Experiments & Analysis]**<br>Xiang Zhang, Chao Zhang, Ju Fan, Guoliang Li, Xiaoyong Du [[paper]](https://doi.org/10.1145/3802125) [[code]](https://github.com/ruc-datalab/VecBench) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>

**VLDB 2026**

- <a name="p-an-experimental-evaluation-of-hybrid-querying-on-vectors"></a>**An Experimental Evaluation of Hybrid Querying on Vectors**<br>Jiaxu Zhu, Jiayu Yuan, Kaiwen Yang, Xiaobao Chen, Shihuan Yu, Hongchang Lv, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p183-zheng.pdf) [[code]](https://github.com/zhujx001/Hybrid-ANNS-Experiment) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-balancing-the-blend-an-experimental-analysis-of-trade-offs-i"></a>**Balancing the Blend: An Experimental Analysis of Trade-offs in Hybrid Search**<br>Mengzhao Wang, Boyu Tan, Yunjun Gao, Hai Jin, Yingfeng Zhang, Xiangyu Ke, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p1715-gao.pdf) [[code]](https://github.com/infiniflow/infinity) `hybrid`<br><sub>Also in: Hybrid Search Algorithms</sub>
- <a name="p-disk-resident-graph-ann-search-an-experimental-evaluation"></a>**Disk-Resident Graph ANN Search: An Experimental Evaluation** *(accepted, to appear)*<br>Xiaoyu Chen, Jinxiu Qu, Yitong Song, et al. [[arXiv]](https://arxiv.org/abs/2603.01779) [[code]](https://github.com/hkbudb/disk-vss-survey) `disk` `graph`<br><sub>Also in: Out-of-Core ANNS Systems · PVLDB 2026 per the code README; not yet in DBLP.</sub>
- <a name="p-revisiting-filtered-ann-benchmarks-a-hardness-controlled-ben"></a>**Revisiting Filtered ANN Benchmarks: A Hardness-Controlled Benchmark Generator for Realistic Evaluation**<br>Mintaek Lim, Dogeun Kim, Minwoo Kim, Jaeyoung Do [[paper]](https://www.vldb.org/pvldb/vol19/p2763-lim.pdf) [[code]](https://github.com/AIDAS-Lab/FANN_Benchmark) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-towards-robustness-a-critique-of-current-vector-database-ass"></a>**Towards Robustness: A Critique of Current Vector Database Assessments** *(accepted, to appear)*<br>Zikai Wang, Qianxi Zhang, Baotong Lu, et al. [[arXiv]](https://arxiv.org/abs/2507.00379) [[code]](https://github.com/khaiwang/ANN-Robustness-Submission) `robustness`<br><sub>VLDB 2026 per the artifact README; not yet in DBLP.</sub>

**SIGMOD 2025**

- <a name="p-graph-based-vector-search-an-experimental-evaluation-of-the-"></a>**Graph-Based Vector Search: An Experimental Evaluation of the State-of-the-Art**<br>Ilias Azizi, Karima Echihabi, Themis Palpanas [[paper]](https://doi.org/10.1145/3709693) [[arXiv]](https://arxiv.org/abs/2502.05575) [[code]](https://github.com/iliasazizi/GVS) `graph`

**VLDB 2025**

- <a name="p-bigvectorbench-heterogeneous-data-embedding-and-compound-que"></a>**BigVectorBench: Heterogeneous Data Embedding and Compound Queries are Essential in Evaluating Vector Databases**<br>Guoxin Kang, Zhongxin Ge, Jingpei Hu, Xueya Zhang, Lei Wang, Jianfeng Zhan [[paper]](https://www.vldb.org/pvldb/vol18/p1536-zhan.pdf) [[code]](https://github.com/BenchCouncil/BigVectorBench)
- <a name="p-steiner-hardness-a-query-hardness-measure-for-graph-based-an"></a>![New](https://img.shields.io/badge/New-ff69b4) **Steiner-Hardness: A Query Hardness Measure for Graph-Based ANN Indexes**<br>Zeyu Wang, Qitong Wang, Xiaoxing Cheng, Peng Wang, Themis Palpanas, Wei Wang [[paper]](https://vldb.org/pvldb/vol17/p4668-wang.pdf) [[arXiv]](https://arxiv.org/abs/2408.13899) [[code]](https://github.com/DSM-fudan/Steiner-hardness) `graph` `hardness`<br><sub>Also in: ANNS Search Optimization & Tuning · PVLDB 17(13), presented at VLDB 2025.</sub>

#### Workload Characterization

_In-depth analyses of where time, I/O and memory go; design-space explorations; characterization on specific hardware or systems._


**SIGMOD 2026**

- <a name="p-an-in-depth-study-of-filter-agnostic-vector-search-on-a-post"></a>**An In-Depth Study of Filter-Agnostic Vector Search on a PostgreSQL Database System: [Experiments & Analysis]**<br>Duo Lu, Helena Caminal, Manos Chatzakis, Yannis Papakonstantinou, Yannis Chronis, Vaibhav Jain, et al. [[paper]](https://doi.org/10.1145/3802011) [[arXiv]](https://arxiv.org/abs/2603.23710) [[code]](https://github.com/google-systems-research/fvs) `filtered` `postgres`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-building-stateless-serverless-vector-dbs-via-block-based-dat"></a>**Building Stateless Serverless Vector DBs via Block-based Data Partitioning**<br>Daniel Barcelona Pons, Raúl Gracia Tinedo, Albert Cañadilla-Domingo, Xavier Roca-Canals, Pedro García López [[paper]](https://doi.org/10.1145/3769769) [[code]](https://github.com/neardata-eu/serverless-vdb) `serverless`
- <a name="p-through-the-lens-of-hubness-a-revisit-on-graph-based-approxi"></a>**Through the Lens of Hubness: A Revisit on Graph-Based Approximate Nearest Neighbor Search: [Experiments & Analysis]**<br>Xiaoliang Xu, Haonan Dai, Can Li, Mengzhao Wang, Qiang Yue [[paper]](https://doi.org/10.1145/3802120) [[code]](https://github.com/H40NaN/GraphANNS-Hubness) `graph`

**VLDB 2026**

- <a name="p-i-o-optimizations-in-graph-based-disk-resident-approximate-n"></a>**I/O Optimizations in Graph-Based Disk-Resident Approximate Nearest Neighbor Search: A Design Space Exploration**<br>Liang Li, Shufeng Gong, Yanan Yang, Yiduo Wang, Jie Wu [[paper]](https://www.vldb.org/pvldb/vol19/p1484-li.pdf) [[code]](https://github.com/LeonLee666/IObench4DiskANN) `disk`<br><sub>Also in: Out-of-Core ANNS Systems</sub>

**MICRO 2025**

- <a name="p-characterizing-and-optimizing-realistic-workloads-on-a-comme"></a>**Characterizing and Optimizing Realistic Workloads on a Commercial Compute-in-SRAM Device**<br>Niansong Zhang, Wenbo Zhu, Courtney Golden, et al. [[paper]](https://doi.org/10.1145/3725843.3756132) [[arXiv]](https://arxiv.org/abs/2509.05451) [[code]](https://github.com/cornell-zhang/apu-micro25-artifact) `compute-in-sram` `rag`<br><sub>Characterization paper; its main case study is RAG retrieval on the GSI APU.</sub>

#### Surveys

_Surveys and tutorials._


**SIGMOD 2026**

- <a name="p-vector-search-for-the-future-from-memory-resident-static-het"></a>![New](https://img.shields.io/badge/New-ff69b4) **Vector Search for the Future: From Memory-Resident, Static Heterogeneous Storage, to Cloud-Native Architectures** *(accepted, to appear)*<br>(see list) [[arXiv]](https://arxiv.org/abs/2601.01937) `disk` `cloud`<br><sub>Survey/tutorial; venue as listed by awesome-olap-paper, not yet confirmed.</sub>

**VLDB 2026**

- <a name="p-advances-of-query-processing-in-vector-databases"></a>**Advances of Query Processing in Vector Databases**<br>Jiadong Xie, Yingfan Liu, Jeffrey Xu Yu [[paper]](https://www.vldb.org/pvldb/vol19/p4893-xie.pdf)

**VLDB 2025**

- <a name="p-filtered-vector-search-state-of-the-art-and-research-challen"></a>**Filtered Vector Search: State-of-the-art and Research Challenges**<br>Helena Caminal, Yannis Chronis, Yannis Papakonstantinou, Fatma Özcan, Anastasia Ailamaki [[paper]](https://www.vldb.org/pvldb/vol18/p5488-caminal.pdf) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>

<div align="right"><a href="#readme-index">↑ Back to index</a></div>
<!-- END GENERATED -->
