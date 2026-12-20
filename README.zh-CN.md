# bio-plotting｜发表级科研作图目录与统计质控清单

[English](README.md) | 中文说明

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Academic Homepage](https://img.shields.io/badge/Homepage-sunxiangrong.github.io-17324D)](https://sunxiangrong.github.io)

沉淀自多组织遗传调控图谱（**SheepGTEx**、**SheepEpimap**）、单细胞图谱（**SheepCA**）及跨物种 Post-GWAS 研究的**发表级科研图表索引、统计质控（QA）检查清单与轻量级命令行检索工具**。

作者身份：SheepGTEx — **X. Sun\***（共同第一作者）；SheepEpimap — **X. Sun\*†**（共同第一作者、共同通讯作者）；SheepCA — X. Zhang\*, **X. Sun\***（第二共同第一作者）。

*\* 共同第一作者 · † 共同通讯作者（标注处）。*

## 目录内容与职责边界

本仓库聚焦**分析完成后的图表选型、统计防错审查与跨项目检索**：

- **`catalog.tsv`** — 收录 **28 类**科研图表（`POP-*` 群体结构与 GWAS、`QTL-*` 分子/互作 QTL 与共定位、`SC-*` 单细胞与跨物种性状映射、`ML-*` 机器学习评估、`OPS-*` 流程汇报），每类均配套投稿前必查的统计质控点（分母核对、多重检验范围、坐标系统对齐与口径边界）。
- **`find_figure.py`** — 零依赖命令行检索脚本，支持按统计方法、图型名称或编号快速查找。
- **`GUIDE.md`** — 使用说明及与上游计算仓库的职责划分。

可直接在 Google Colab 一键运行的绘图 Notebook 模板（内置 `DEMO_MODE=True` 仿真数据）与 HPC 上游计算流程均维护于 **[`BioMultiOmics-Toolkit`](https://github.com/sunxiangrong/BioMultiOmics-Toolkit)**（`02_interactive_notebooks/01_shared_plotting_templates/`）。

## 快速使用

```bash
# 按关键词检索图表类型与统计 QA 清单
python3 find_figure.py coloc
python3 find_figure.py single-cell
python3 find_figure.py upset
```

## 相关公开仓库

- **[`BioMultiOmics-Toolkit`](https://github.com/sunxiangrong/BioMultiOmics-Toolkit)** — HPC 数据处理流程、12 组多组学/Post-GWAS 方法模块及 12 套 Colab 交互式作图与分析 Notebook。
- **[`SheepCellAtlas`](https://github.com/sunxiangrong/SheepCellAtlas)** — 绵羊单细胞图谱（`SheepCA`）公开遗传调控与绘图代码库。
- **个人学术主页** — [https://sunxiangrong.github.io](https://sunxiangrong.github.io)

**联系邮箱：** [xiangrong.sun@ucdconnect.ie](mailto:xiangrong.sun@ucdconnect.ie) · **GitHub：** [github.com/sunxiangrong](https://github.com/sunxiangrong)

— Xiangrong
