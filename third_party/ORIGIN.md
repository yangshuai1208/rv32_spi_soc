# PicoRV32 来源记录

上游 https://github.com/YosysHQ/picorv32
固定提交 ef203c2b0a3fb793280f5114941416c425c5b461
永久链接 https://github.com/YosysHQ/picorv32/tree/ef203c2b0a3fb793280f5114941416c425c5b461

本目录仅选取下列三个上游文件，完整保留原文、版权及 ISC 许可。上游 README 中其他相对链接指向完整仓库。Git 对象编号可在工程根目录用 git hash-object 加文件路径复核。

| 原文件 | Git blob ID |
|---|---|
| picorv32.v | cc45fa998f1857b06a856ea59b931f6c37e06b34 |
| README.md | e0adc3a1561244c35d81c3ed45751aef7753fbe2 |
| COPYING | 3027e19c5c1145f5c9f655efaf12e3ab157b6701 |

源码使用 LF 换行。项目只复用原生接口 picorv32。集成配置应在后续自研封装中显式设置。升级前先评审接口差异，再替换文件、更新提交记录及校验清单。
