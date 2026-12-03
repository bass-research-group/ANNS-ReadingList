# VLDB

ANNS and vector search papers at VLDB, all years. Generated from [`data/papers/`](../../data/papers/); edit those files, not this one.

## VLDB 2027

### ANNS Indexing Algorithms

- <a name="p-camp-hnsw-hardware-topological-co-design-for-ood-robust-anns"></a>![New](https://img.shields.io/badge/New-ff69b4) **CAMP-HNSW: Hardware-Topological Co-Design for OOD-Robust ANNS via Cache Alignment and Targeted Rewiring**<br>Huijun Jin, Sanghyun Park [[paper]](https://www.vldb.org/pvldb/vol20/p438-jin.pdf) [[code]](https://github.com/huijunjin/CAMP-HNSW) `graph` `ood` `cache-aware`
- <a name="p-merit-efficient-in-place-deletion-for-dynamic-graph-based-ap"></a>![New](https://img.shields.io/badge/New-ff69b4) **MERIT: Efficient In-Place Deletion for Dynamic Graph-Based Approximate Nearest Neighbor Indexes** *(accepted, to appear)*<br>Wu et al. [[arXiv]](https://arxiv.org/abs/2607.29173) `dynamic` `graph`<br><sub>VLDB 2027 per awesome-vector-ANN-search-papers; not yet confirmed.</sub>

### ANNS Search Optimization & Tuning

- <a name="p-vader-filtered-vector-search-with-declarative-recall"></a>![New](https://img.shields.io/badge/New-ff69b4) **VADER: Filtered Vector Search with Declarative Recall**<br>Manos Chatzakis, Duo Lu, Helena Caminal, Yannis Chronis, Fatma Özcan, Yannis Papakonstantinou, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p927-chatzakis.pdf) [[arXiv]](https://arxiv.org/abs/2609.38053) `filtered` `early-termination`<br><sub>Also in: Filtered ANNS Algorithms</sub>

### Filtered ANNS Algorithms

- <a name="p-vectormaton-efficient-vector-search-with-pattern-constraints"></a>**VectorMaton: Efficient Vector Search with Pattern Constraints via an Enhanced Suffix Automaton** *(accepted, to appear)*<br>Haoxuan Xie, Siqiang Luo [[arXiv]](https://arxiv.org/abs/2603.01525) [[code]](https://github.com/ForwardStar/VectorMaton)

### Hybrid Search Algorithms

- <a name="p-coral-cross-modal-vector-retrieval-via-incremental-graph-con"></a>**CORAL: Cross-modal Vector Retrieval via Incremental Graph Construction at Scale**<br>Shixin Wan, Guoyu Hu, Yifan Wu, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p95-wan.pdf) [[arXiv]](https://arxiv.org/abs/2610.11230) `graph` `cross-modal` `dynamic`
- <a name="p-polygraph-an-efficient-multi-vector-index-for-approximate-ne"></a>![New](https://img.shields.io/badge/New-ff69b4) **PolyGraph: An Efficient Multi-Vector Index for Approximate Nearest-Neighbor Search on Multi-Vector Data**<br>Mengtong Xu, James Pan, Guoliang Li [[paper]](https://www.vldb.org/pvldb/vol20/p663-xu.pdf) `multi-vector` `graph`
- <a name="p-prior-free-indexing-for-cross-modal-vector-search"></a>![New](https://img.shields.io/badge/New-ff69b4) **Prior-Free Indexing for Cross-Modal Vector Search**<br>(authors to be filled in) [[paper]](https://www.vldb.org/pvldb/vol20/p581-xie.pdf) `cross-modal` `ood`
- <a name="p-streamplaid-efficient-incremental-indexing-via-monotonic-rad"></a>![New](https://img.shields.io/badge/New-ff69b4) **StreamPLAID: Efficient Incremental Indexing via Monotonic Radius Hierarchical Partitioning for Multi-Vector Retrieval**<br>Chunming Ma, Xujia Li, Quanqing Xu, Chuanhui Yang, Lei Chen [[paper]](https://www.vldb.org/pvldb/vol20/p899-ma.pdf) [[code]](https://github.com/Matthew202209/StreamPLAID) `multi-vector` `dynamic`

### Out-of-Core ANNS Systems

- <a name="p-navis-concurrent-search-and-update-with-low-position-seeking"></a>![New](https://img.shields.io/badge/New-ff69b4) **NAVIS: Concurrent Search and Update with Low Position-Seeking Overhead in On-SSD Graph-Based Vector Search**<br>Jaeyong Song, Hongsun Jang, Changmin Shin, Seongyeon Park, Yong Jae Ryoo, Seo Jin Park, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p481-song.pdf) [[arXiv]](https://arxiv.org/abs/2605.11523) [[code]](https://github.com/AIS-SNU/NAVIS) `disk` `dynamic` `graph`

### Distributed ANNS Systems

- <a name="p-alloy-fault-tolerant-ann-search-at-near-zero-storage-overhea"></a>![New](https://img.shields.io/badge/New-ff69b4) **Alloy: Fault-Tolerant ANN Search at Near-Zero Storage Overhead via Redundancy Unification**<br>(authors to be filled in) [[paper]](https://www.vldb.org/pvldb/vol20/p496-bi.pdf) `fault-tolerance`<br><sub>Sub-topic guessed from the title; no abstract found yet.</sub>
- <a name="p-sparsepath-efficient-search-and-updates-for-distributed-in-m"></a>![New](https://img.shields.io/badge/New-ff69b4) **SparsePath: Efficient Search and Updates for Distributed In-Memory Graph-Based ANNS**<br>Wonseok Oh, Woojin Seong, Youngsok Kim, Joonsung Kim [[paper]](https://www.vldb.org/pvldb/vol20/p770-oh.pdf) [[code]](https://github.com/CISA-SKKU/SparsePath) `rdma` `dynamic` `graph`

### Vector Databases & Other Systems

- <a name="p-can-you-trust-the-vectors-in-your-vector-database-black-hole"></a>**Can You Trust the Vectors in Your Vector Database? Black-Hole Attack from Embedding Space Defects**<br>Hanxi Li, Jiale Lao, Zhengmao Ye, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p31-li.pdf) [[arXiv]](https://arxiv.org/abs/2604.05480) [[code]](https://github.com/hanxi19/Black_Hole_Attack_for_Vector_Database) `security` `hubness`
- <a name="p-federated-vector-retrieval-across-heterogeneous-vectordbs"></a>![New](https://img.shields.io/badge/New-ff69b4) **Federated Vector Retrieval across Heterogeneous VectorDBs**<br>Mintaek Lim, Sieun Hyeon, Geon Choi, Jaeyoung Do [[paper]](https://www.vldb.org/pvldb/vol20/p912-lim.pdf) [[arXiv]](https://arxiv.org/abs/2611.01514) [[code]](https://github.com/AIDASLab/HVMap) `embedding-models` `federated`
- <a name="p-hnsecw-a-logarithmic-time-mpc-protocol-for-approximate-neare"></a>**HNSecW: A Logarithmic-Time MPC Protocol for Approximate Nearest Neighbor Search**<br>Fahong Zhang, Weijie Jin, Lixu Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol20/p284-zhang.pdf) `privacy` `mpc` `graph`

### Benchmarks

- <a name="p-diskveclab-a-deployment-realistic-evaluation-framework-for-d"></a>**DiskVecLab: A Deployment-Realistic Evaluation Framework for Disk-Based Vector Search** *(accepted, to appear)*<br>Yuxiang Wang, Yongxin Tong, Shuyuan Li, et al. [[code]](https://github.com/alibaba/DiskVecLab) `disk`<br><sub>Also in: Out-of-Core ANNS Systems</sub>

## VLDB 2026

### ANNS Indexing Algorithms

- <a name="p-a-topology-aware-localized-update-strategy-for-graph-based-a"></a>**A Topology-Aware Localized Update Strategy for Graph-Based ANN Index**<br>Song Yu, Shengyuan Lin, Shufeng Gong, Yongqing Xie, Ruicheng Liu, Yijie Zhou, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p495-yu.pdf) [[code]](https://github.com/iDC-NEU/Greator) `graph` `dynamic`
- <a name="p-conda-a-connectivity-aware-dynamic-index-for-approximate-nea"></a>**CONDA: A Connectivity-Aware Dynamic Index for Approximate Nearest Neighbor Search over Evolving Data**<br>Darae Lee, Min-Soo Kim [[paper]](https://www.vldb.org/pvldb/vol19/p3357-lee.pdf) [[code]](https://github.com/darae-lee/CONDA) `dynamic` `graph`
- <a name="p-hexa-a-disjoint-subgraph-based-indexing-framework-for-approx"></a>**HEXA: A Disjoint-Subgraph-Based Indexing Framework for Approximate Nearest Neighbor Search at Billion Scale**<br>Yifei Xu, Yanyan Shen, Youmin Chen, Linpeng Huang [[paper]](https://www.vldb.org/pvldb/vol19/p2922-shen.pdf) `graph` `billion-scale`
- <a name="p-jhq-johnson-lindenstrauss-enhanced-hierarchical-quantization"></a>**JHQ: Johnson-Lindenstrauss Enhanced Hierarchical Quantization for High-Dimensional Approximate Nearest Neighbor Search**<br>Jiabao Han, Mengxuan Zhang, Goce Trajcevski [[paper]](https://www.vldb.org/pvldb/vol19/p1530-han.pdf) [[code]](https://github.com/ANU-DB-Mengxuan-Group/VLDB26-JHQ) `quantization`
- <a name="p-quantization-meets-projection-a-happy-marriage-for-approxima"></a>**Quantization Meets Projection: A Happy Marriage for Approximate k-Nearest Neighbor Search**<br>Mingyu Yang, Liuchang Jing, Wentao Li, Wei Wang [[paper]](https://www.vldb.org/pvldb/vol19/p1240-yang.pdf) [[code]](https://github.com/mingyu-hkustgz/RESQ) `quantization`
- <a name="p-sparse-neighborhood-graph-based-approximate-nearest-neighbor"></a>**Sparse Neighborhood Graph-Based Approximate Nearest Neighbor Search Revisited: Theoretical Analysis and Optimization**<br>Xinran Ma, Zhaoqi Zhou, Chuan Zhou, Zaijiu Shang, Guoliang Li, Zhiming Ma [[paper]](https://www.vldb.org/pvldb/vol19/p2817-zhou.pdf) [[code]](https://github.com/maxila320/OPT-SNG) `graph` `theory`

### ANNS Search Optimization & Tuning

- <a name="p-annie-a-learned-query-cost-estimator-for-graph-based-approxi"></a>**ANNiE: A Learned Query Cost Estimator for Graph-Based Approximate Nearest Neighbor Search**<br>Zeyu Wang, Manos Chatzakis, Qitong Wang, Themis Palpanas, Peng Wang, Wei Wang [[paper]](https://www.vldb.org/pvldb/vol19/p3820-wang.pdf) [[code]](https://github.com/CaucherWang/ANNiE) `graph` `cost-model`
- <a name="p-bbc-improving-large-approximate-nearest-neighbor-search-with"></a>**BBC: Improving Large-𝑘 Approximate Nearest Neighbor Search with a Bucket-based Result Collector**<br>Ziqi Yin, Gao Cong, Kai Zeng, Jinwei Zhu, Bin Cui [[paper]](https://www.vldb.org/pvldb/vol19/p3468-yin.pdf) [[code]](https://github.com/Heisenberg-Yin/BBC) `large-k`
- <a name="p-conann-conformal-approximate-nearest-neighbor-search"></a>**ConANN: Conformal Approximate Nearest Neighbor Search**<br>Sonia Horchidan, Fabian Zeiher, Henrik Boström, Paris Carbone [[paper]](https://www.vldb.org/pvldb/vol19/p29-horchidan.pdf) [[code]](https://github.com/soniahorchidan/conann)
- <a name="p-qbat-model-based-query-budget-autotuner-for-clustering-based"></a>**QBAT: Model-based Query Budget Autotuner for Clustering-based Approximate Nearest Neighbor Search**<br>Jonghyun Bae, Tae Jun Ham, Alan Li, Supawit Chockchowwat, Yannis Papakonstantinou [[paper]](https://www.vldb.org/pvldb/vol19/p3091-chockchowwat.pdf) `ivf` `tuning`

### Filtered ANNS Algorithms

- <a name="p-cgif-combining-proximity-graphs-and-inverted-files-for-effic"></a>**CGIF: Combining Proximity Graphs and Inverted Files for Efficient Filtered Vector Search over Arbitrary Predicates**<br>Jiarui Luo, Chaoji Zuo, Dong Deng [[paper]](https://www.vldb.org/pvldb/vol19/p3663-luo.pdf) [[code]](https://github.com/rutgers-db/CGIF)
- <a name="p-elastic-index-selection-for-label-hybrid-aknn-search"></a>**Elastic Index Selection for Label-Hybrid AKNN Search**<br>Mingyu Yang, Wenxuan Xia, Wentao Li, Raymond Chi-Wing Wong, Wei Wang [[paper]](https://www.vldb.org/pvldb/vol19/p617-yang.pdf) [[code]](https://github.com/mingyu-hkustgz/LabelANN)
- <a name="p-gas-a-lightweight-framework-for-filtered-search-over-wide-ta"></a>**GAS: A Lightweight Framework for Filtered Search over Wide-table Vectors**<br>Ziyuan He, Yuxiang Wang, Yu Sun, Zijie Ma, Hui Li, Qian Tao, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p3133-tong.pdf)
- <a name="p-harmonizing-efficiency-and-accuracy-in-filtered-vector-searc"></a>**Harmonizing Efficiency and Accuracy in Filtered Vector Search**<br>Zixiang Zhou, Xuhao Chen [[paper]](https://www.vldb.org/pvldb/vol19/p2059-chen.pdf) [[code]](https://github.com/zhouzixiang2004/BigFANN)<br><sub>The BigFANN paper.</sub>
- <a name="p-rnsg-a-range-aware-graph-index-for-efficient-range-filtered-"></a>**RNSG: A Range-Aware Graph Index for Efficient Range-Filtered Approximate Nearest Neighbor Search**<br>Zhiqiu Zou, Ziqi Yin, Rong-Hua Li, Hongchao Qin, Qiangqiang Dai, Guoren Wang [[paper]](https://www.vldb.org/pvldb/vol19/p2839-zou.pdf) [[code]](https://github.com/fallleaves01/R-NSG)

### GPU-Accelerated ANNS Systems

- <a name="p-gpu-accelerated-anns-quantized-for-speed-built-for-change"></a>**GPU-Accelerated ANNS: Quantized for Speed, Built for Change**<br>Hunter McCoy, Zikun Wang, Prashant Pandey [[paper]](https://www.vldb.org/pvldb/vol19/p3413-pandey.pdf) [[code]](https://github.com/zikunw/jasper) `quantization` `dynamic`
- <a name="p-gpu-native-approximate-nearest-neighbor-search-with-ivf-rabi"></a>**GPU-Native Approximate Nearest Neighbor Search with IVF-RaBitQ: Fast Index Build and Search**<br>Jifan Shi, Jianyang Gao, James Xia, Tamas B. Fehér, Cheng Long [[paper]](https://www.vldb.org/pvldb/vol19/p3454-shi.pdf) [[code]](https://github.com/VectorDB-NTU/cuvs_rabitq) `quantization`
- <a name="p-svfusion-a-cpu-gpu-co-processing-architecture-for-large-scal"></a>**SVFusion: A CPU-GPU Co-Processing Architecture for Large-Scale Real-Time Vector Search**<br>Yuchen Peng, Dingyu Yang, Zhongle Xie, Ji Sun, Lidan Shou, Ke Chen, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p1074-yang.pdf) [[code]](https://github.com/zjuDBxAI/svfusion) `dynamic`

### Distributed ANNS Systems

- <a name="p-fedbridge-a-federated-query-engine-over-embedding-heterogene"></a>**FedBridge: A Federated Query Engine over Embedding-Heterogeneous Vector Databases**<br>Yuxiang Wang, Ruixi Hu, Ziyuan He, Zhilin Liang, Xinyu Zhao, Yongxin Tong [[paper]](https://www.vldb.org/pvldb/vol19/p4498-tong.pdf) [[code]](https://github.com/Roy-buaa/FedBridge) `federated`
- <a name="p-red-anns-a-rdma-enabled-distributed-framework-for-graph-base"></a>**RED-ANNS: A RDMA-Enabled Distributed Framework for Graph-Based Approximate Nearest Neighbor Search**<br>Yue Chen, Kai Zhang, Sipeng Chen, Shihai Xiao, Xiaomin Zou, Ren Ren, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p399-chen.pdf) [[code]](https://github.com/cheenyuee/RED-ANNS) `rdma` `graph`

### Vector Databases & Other Systems

- <a name="p-aker-density-aware-approximate-caching-for-vector-search"></a>**Aker: Density-Aware Approximate Caching for Vector Search**<br>Sukjoon Oh, Minki Kang, Dohyun Kim, Baotong Lu, Jing Liu, Qianxi Zhang, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p2727-oh.pdf) [[code]](https://github.com/sjoon-oh/Aker) `caching`
- <a name="p-nova-a-multi-purpose-vector-engine-for-low-latency-multi-ten"></a>**Nova: A Multi-Purpose Vector Engine for Low-Latency, Multi-Tenant, and Cross-Table Hybrid Retrieval**<br>Dechuang Chen, Bing Chen, Jianwei Lu, Zhiwei Wu, Zeyu Yang, Qiang Gu, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p4453-zhou.pdf) `hybrid` `vector-db`<br><sub>Also in: Hybrid Search Algorithms</sub>
- <a name="p-retroinfer-a-vector-storage-engine-for-scalable-long-context"></a>**RetroInfer: A Vector Storage Engine for Scalable Long-Context LLM Inference**<br>Yaoqi Chen, Jinkai Zhang, Baotong Lu, Qianxi Zhang, Chengruidong Zhang, Jing Liu, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p1016-lu.pdf) [[code]](https://github.com/microsoft/RetrievalAttention) `kvcache`
- <a name="p-sql-native-vector-search-at-billion-scale-in-presto"></a>**SQL-Native Vector Search at Billion Scale in Presto**<br>Zhichen Xu, Ge Gao, Ke Wang, Aakash Deep, Junjie Qi, Jort Gemmeke, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p4182-xu.pdf) `vector-db`
- <a name="p-tenginedb-v-an-olap-native-vector-search-system-for-large-wo"></a>**TEngineDB-V: An OLAP-Native Vector Search System for Large-𝑘 Workloads at Tencent**<br>Xufei Wu, Pengcheng Zhang, Yitong Song, Xiaobo Zhang, Anqi Liang, Kai Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p3955-zhou.pdf) `vector-db`
- <a name="p-v3db-audit-on-demand-zero-knowledge-proofs-for-verifiable-ve"></a>**V3DB: Audit-on-Demand Zero-Knowledge Proofs for Verifiable Vector Search over Committed Snapshots**<br>Zipeng Qiu, Wenjie Qu, Jiaheng Zhang, Binhang Yuan [[paper]](https://www.vldb.org/pvldb/vol19/p2604-qiu.pdf) [[code]](https://github.com/TabibitoQZP/zk-IVF-PQ) `zkp` `verifiable`

### Benchmarks

- <a name="p-an-experimental-evaluation-of-hybrid-querying-on-vectors"></a>**An Experimental Evaluation of Hybrid Querying on Vectors**<br>Jiaxu Zhu, Jiayu Yuan, Kaiwen Yang, Xiaobao Chen, Shihuan Yu, Hongchang Lv, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p183-zheng.pdf) [[code]](https://github.com/zhujx001/Hybrid-ANNS-Experiment) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-balancing-the-blend-an-experimental-analysis-of-trade-offs-i"></a>**Balancing the Blend: An Experimental Analysis of Trade-offs in Hybrid Search**<br>Mengzhao Wang, Boyu Tan, Yunjun Gao, Hai Jin, Yingfeng Zhang, Xiangyu Ke, et al. [[paper]](https://www.vldb.org/pvldb/vol19/p1715-gao.pdf) [[code]](https://github.com/infiniflow/infinity) `hybrid`<br><sub>Also in: Hybrid Search Algorithms</sub>
- <a name="p-disk-resident-graph-ann-search-an-experimental-evaluation"></a>**Disk-Resident Graph ANN Search: An Experimental Evaluation** *(accepted, to appear)*<br>Xiaoyu Chen, Jinxiu Qu, Yitong Song, et al. [[arXiv]](https://arxiv.org/abs/2603.01779) [[code]](https://github.com/hkbudb/disk-vss-survey) `disk` `graph`<br><sub>Also in: Out-of-Core ANNS Systems · PVLDB 2026 per the code README; not yet in DBLP.</sub>
- <a name="p-revisiting-filtered-ann-benchmarks-a-hardness-controlled-ben"></a>**Revisiting Filtered ANN Benchmarks: A Hardness-Controlled Benchmark Generator for Realistic Evaluation**<br>Mintaek Lim, Dogeun Kim, Minwoo Kim, Jaeyoung Do [[paper]](https://www.vldb.org/pvldb/vol19/p2763-lim.pdf) [[code]](https://github.com/AIDAS-Lab/FANN_Benchmark) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-towards-robustness-a-critique-of-current-vector-database-ass"></a>**Towards Robustness: A Critique of Current Vector Database Assessments** *(accepted, to appear)*<br>Zikai Wang, Qianxi Zhang, Baotong Lu, et al. [[arXiv]](https://arxiv.org/abs/2507.00379) [[code]](https://github.com/khaiwang/ANN-Robustness-Submission) `robustness`<br><sub>VLDB 2026 per the artifact README; not yet in DBLP.</sub>

### Workload Characterization

- <a name="p-i-o-optimizations-in-graph-based-disk-resident-approximate-n"></a>**I/O Optimizations in Graph-Based Disk-Resident Approximate Nearest Neighbor Search: A Design Space Exploration**<br>Liang Li, Shufeng Gong, Yanan Yang, Yiduo Wang, Jie Wu [[paper]](https://www.vldb.org/pvldb/vol19/p1484-li.pdf) [[code]](https://github.com/LeonLee666/IObench4DiskANN) `disk`<br><sub>Also in: Out-of-Core ANNS Systems</sub>

### Surveys

- <a name="p-advances-of-query-processing-in-vector-databases"></a>**Advances of Query Processing in Vector Databases**<br>Jiadong Xie, Yingfan Liu, Jeffrey Xu Yu [[paper]](https://www.vldb.org/pvldb/vol19/p4893-xie.pdf)

## VLDB 2025

### ANNS Indexing Algorithms

- <a name="p-accelerating-approximate-nearest-neighbor-search-in-hierarch"></a>**Accelerating Approximate Nearest Neighbor Search in Hierarchical Graphs: Efficient Level Navigation with Shortcuts**<br>Zengyang Gong, Yuxiang Zeng, Lei Chen [[paper]](https://www.vldb.org/pvldb/vol18/p3518-chen.pdf) `graph`
- <a name="p-cracking-vector-search-indexes"></a>**Cracking Vector Search Indexes**<br>Vasilis Mageirakos, Bowen Wu, Gustavo Alonso [[paper]](https://www.vldb.org/pvldb/vol18/p3951-mageirakos.pdf) [[code]](https://github.com/mageirakos/crack-ivf-vldb) `adaptive`
- <a name="p-gti-graph-based-tree-index-with-logarithm-updates-for-neares"></a>**GTI: Graph-based Tree Index with Logarithm Updates for Nearest Neighbor Search in High-Dimensional Spaces**<br>Ruiyao Ma, Yifan Zhu, Baihua Zheng, Lu Chen, Congcong Ge, Yunjun Gao [[paper]](https://www.vldb.org/pvldb/vol18/p986-gao.pdf) [[code]](https://github.com/ZJU-DAILY/GTI-Graph-based-Tree-Index) `dynamic`
- <a name="p-maximum-inner-product-is-query-scaled-nearest-neighbor"></a>**Maximum Inner Product is Query-Scaled Nearest Neighbor**<br>Tingyang Chen, Cong Fu, Kun Wang, Xiangyu Ke, Yunjun Gao, Wenchao Zhou, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p1770-ke.pdf) [[code]](https://github.com/ZJU-DAILY/PSP) `mips`
- <a name="p-not-small-enough-segpq-a-learned-approach-to-compress-produc"></a>**Not Small Enough? SegPQ: A Learned Approach to Compress Product Quantization Codebooks**<br>Qiyu Liu, Yanlin Qi, Siyuan Han, Jingshu Peng, Jin Li, Lei Chen [[paper]](https://www.vldb.org/pvldb/vol18/p3730-liu.pdf) [[code]](https://github.com/qyliu-hkust/segpq) `quantization`
- <a name="p-revisiting-the-index-construction-of-proximity-graph-based-a"></a>**Revisiting the Index Construction of Proximity Graph-Based Approximate Nearest Neighbor Search**<br>Shuo Yang, Jiadong Xie, Yingfan Liu, Jeffrey Xu Yu, Xiyue Gao, Qianru Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p1825-liu.pdf) [[code]](https://github.com/xdyangsh/FastKCNA) `graph`
- <a name="p-wolverine-highly-efficient-monotonic-search-path-repair-for-"></a>**Wolverine: Highly Efficient Monotonic Search Path Repair for Graph-based ANN Index Updates**<br>Dawei Liu, Bolong Zheng, Ziyang Yue, Fuhao Ruan, Xiaofang Zhou, Christian S. Jensen [[paper]](https://www.vldb.org/pvldb/vol18/p2268-zheng.pdf) [[code]](https://github.com/LDW2020/Wolverine) `graph` `dynamic`

### ANNS Search Optimization & Tuning

- <a name="p-cardinality-estimation-for-similarity-search-on-high-dimensi"></a>**Cardinality Estimation for Similarity Search on High-Dimensional Data Objects: The Impact of Reference Objects**<br>Hai Lan, Shixun Huang, Zhifeng Bao, Renata Borovica-Gajic [[paper]](https://www.vldb.org/pvldb/vol18/p544-bao.pdf) [[code]](https://github.com/rmitbggroup/CE4HD)
- <a name="p-efficient-data-aware-distance-comparison-operations-for-high"></a>**Efficient Data-aware Distance Comparison Operations for High-Dimensional Approximate Nearest Neighbor Search**<br>Liwei Deng, Penghao Chen, Ximu Zeng, Tianfu Wang, Yan Zhao, Kai Zheng [[paper]](https://www.vldb.org/pvldb/vol18/p812-zheng.pdf) [[code]](https://github.com/Ur-Eine/DADE)

### Filtered ANNS Algorithms

- <a name="p-dynamic-range-filtering-approximate-nearest-neighbor-search"></a>**Dynamic Range-Filtering Approximate Nearest Neighbor Search**<br>Zhencan Peng, Miao Qiao, Wenchao Zhou, Feifei Li, Dong Deng [[paper]](https://www.vldb.org/pvldb/vol18/p3256-deng.pdf) [[code]](https://github.com/rutgers-db/DynamicSegmentGraph) `dynamic`
- <a name="p-sieve-effective-filtered-vector-search-with-collection-of-in"></a>**SIEVE: Effective Filtered Vector Search with Collection of Indexes**<br>Zhaoheng Li, Silu Huang, Wei Ding, Yongjoo Park, Jianjun Chen [[paper]](https://www.vldb.org/pvldb/vol18/p4723-li.pdf) [[code]](https://github.com/BillyZhaohengLi/SIEVE-vldb25)
- <a name="p-unify-unified-index-for-range-filtered-approximate-nearest-n"></a>**UNIFY: Unified Index for Range Filtered Approximate Nearest Neighbors Search**<br>Anqi Liang, Pengcheng Zhang, Bin Yao, Zhongpu Chen, Yitong Song, Guangxu Cheng [[paper]](https://www.vldb.org/pvldb/vol18/p1118-yao.pdf) [[code]](https://github.com/sjtu-dbgroup/UNIFY)

### Out-of-Core ANNS Systems

- <a name="p-select-edges-wisely-monotonic-path-aware-graph-layout-optimi"></a>**Select Edges Wisely: Monotonic Path Aware Graph Layout Optimization for Disk-based ANN Search**<br>Ziyang Yue, Bolong Zheng, Ling Xu, Kanru Xu, Shuhao Zhang, Yajuan Du, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p4337-zheng.pdf) [[code]](https://github.com/CodenameYZY/MARGO) `disk` `graph`
- <a name="p-turbocharging-vector-databases-using-modern-ssds"></a>**Turbocharging Vector Databases using Modern SSDs**<br>Joobo Shim, Jaewon Oh, Hongchan Roh, Jaeyoung Do, Sang-Won Lee [[paper]](https://www.vldb.org/pvldb/vol18/p4710-do.pdf) [[code]](https://github.com/FlashSQL/io-optimized-pgvector) `disk`

### Distributed ANNS Systems

- <a name="p-hakes-scalable-vector-database-for-embedding-search-service"></a>**HAKES: Scalable Vector Database for Embedding Search Service**<br>Guoyu Hu, Shaofeng Cai, Tien Tuan Anh Dinh, Zhongle Xie, Cong Yue, Gang Chen, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p3049-ooi.pdf) [[code]](https://github.com/nusdbsystem/HAKES)
- <a name="p-unleashing-graph-partitioning-for-large-scale-nearest-neighb"></a>**Unleashing Graph Partitioning for Large-Scale Nearest Neighbor Search**<br>Lars Gottesbüren, Laxman Dhulipala, Rajesh Jayaram, Jakub Lacki [[paper]](https://www.vldb.org/pvldb/vol18/p1649-gottesbueren.pdf) [[code]](https://github.com/larsgottesbueren/gp-ann) `partition`
- <a name="p-vstream-a-distributed-streaming-vector-search-system"></a>**VStream: A Distributed Streaming Vector Search System**<br>Shenghao Gong, Haobo Sun, Ziquan Fang, Liu Liu, Lu Chen, Yunjun Gao [[paper]](https://www.vldb.org/pvldb/vol18/p1593-gao.pdf) [[code]](https://github.com/ZJU-DAILY/VStream) `dynamic`

### Vector Databases & Other Systems

- <a name="p-cost-effective-low-latency-vector-search-with-azure-cosmos-d"></a>**Cost-Effective, Low Latency Vector Search with Azure Cosmos DB**<br>Nitish Upreti, Harsha Vardhan Simhadri, Hari Sudan Sundar, Krishnan Sundaram, Samer Boshra, Balachandar Perumalswamy, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p5166-upreti.pdf) `vector-db` `cloud`
- <a name="p-fedvse-a-privacy-preserving-and-efficient-vector-search-engi"></a>**FedVSE: A Privacy-Preserving and Efficient Vector Search Engine for Federated Databases**<br>Zeheng Fan, Yuxiang Zeng, Zhuanglin Zheng, Yongxin Tong [[paper]](https://www.vldb.org/pvldb/vol18/p5371-tong.pdf) `privacy` `federated`
- <a name="p-gaussdb-vector-a-large-scale-persistent-real-time-vector-dat"></a>**GaussDB-Vector: A Large-Scale Persistent Real-Time Vector Database for LLM Applications**<br>Guoliang Li, Ji Sun, James Pan, Jiang Wang, Yongqing Xie, Ruicheng Liu, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p4951-sun.pdf) `vector-db`
- <a name="p-navix-a-native-vector-index-design-for-graph-dbmss-with-robu"></a>**NaviX: A Native Vector Index Design for Graph DBMSs With Robust Predicate-Agnostic Search Performance**<br>Gaurav Sehgal, Semih Salihoglu [[paper]](https://www.vldb.org/pvldb/vol18/p4438-sehgal.pdf) [[code]](https://github.com/gaurav8297/kuzu) `filtered` `graph-dbms`<br><sub>Also in: Filtered ANNS Algorithms</sub>
- <a name="p-vsag-an-optimized-search-framework-for-graph-based-approxima"></a>**VSAG: An Optimized Search Framework for Graph-based Approximate Nearest Neighbor Search**<br>Xiaoyao Zhong, Haotian Li, Jiabao Jin, Mingyu Yang, Deming Chu, Xiangyu Wang, et al. [[paper]](https://www.vldb.org/pvldb/vol18/p5017-cheng.pdf) [[code]](https://github.com/antgroup/vsag) `graph`

### FPGA & In-storage Acceleration

- <a name="p-chameleon-a-heterogeneous-and-disaggregated-accelerator-syst"></a>**Chameleon: a Heterogeneous and Disaggregated Accelerator System for Retrieval-Augmented Language Models**<br>Wenqi Jiang, Marco Zeller, Roger Waleffe, Torsten Hoefler, Gustavo Alonso [[paper]](https://www.vldb.org/pvldb/vol18/p42-jiang.pdf) [[code]](https://github.com/WenqiJiang/Chameleon) `rag` `disaggregated`
- <a name="p-fast-graph-vector-search-via-hardware-acceleration-and-delay"></a>**Fast Graph Vector Search via Hardware Acceleration and Delayed-Synchronization Traversal**<br>Wenqi Jiang, Hang Hu, Torsten Hoefler, Gustavo Alonso [[paper]](https://www.vldb.org/pvldb/vol18/p3797-jiang.pdf) [[code]](https://github.com/fpgasystems/Falcon-accelerate-graph-vector-search) `fpga` `graph`

### Benchmarks

- <a name="p-bigvectorbench-heterogeneous-data-embedding-and-compound-que"></a>**BigVectorBench: Heterogeneous Data Embedding and Compound Queries are Essential in Evaluating Vector Databases**<br>Guoxin Kang, Zhongxin Ge, Jingpei Hu, Xueya Zhang, Lei Wang, Jianfeng Zhan [[paper]](https://www.vldb.org/pvldb/vol18/p1536-zhan.pdf) [[code]](https://github.com/BenchCouncil/BigVectorBench)
- <a name="p-steiner-hardness-a-query-hardness-measure-for-graph-based-an"></a>![New](https://img.shields.io/badge/New-ff69b4) **Steiner-Hardness: A Query Hardness Measure for Graph-Based ANN Indexes**<br>Zeyu Wang, Qitong Wang, Xiaoxing Cheng, Peng Wang, Themis Palpanas, Wei Wang [[paper]](https://vldb.org/pvldb/vol17/p4668-wang.pdf) [[arXiv]](https://arxiv.org/abs/2408.13899) [[code]](https://github.com/DSM-fudan/Steiner-hardness) `graph` `hardness`<br><sub>Also in: ANNS Search Optimization & Tuning · PVLDB 17(13), presented at VLDB 2025.</sub>

### Surveys

- <a name="p-filtered-vector-search-state-of-the-art-and-research-challen"></a>**Filtered Vector Search: State-of-the-art and Research Challenges**<br>Helena Caminal, Yannis Chronis, Yannis Papakonstantinou, Fatma Özcan, Anastasia Ailamaki [[paper]](https://www.vldb.org/pvldb/vol18/p5488-caminal.pdf) `filtered`<br><sub>Also in: Filtered ANNS Algorithms</sub>
