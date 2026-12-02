# P8 表征子空间与实验汇总

- [实验假设校验](../docs/hypothesis_validation.md)
- [当前汇总总表](../results/summary_table.xlsx)
- [组内数据契约](../docs/CONTRACT.md)

## 输入与运行

从仓库根目录执行。P8 使用 CPU，运行依赖为 numpy、pandas、openpyxl、matplotlib 和 threadpoolctl。其余模型、图片和权重由上游处理。

| 来源 | 默认输入 | 用途 |
|---|---|---|
| P2 | `features/{model}/{setting}/{dataset}_{split}_{cond}.npz` | 128 份完整特征，用于 SVD 和图文主角度 |
| P5 | `results/retrieval_val.csv`、`retrieval_test.csv`、`drift_cosine.csv` | 双向检索和三种漂移参照 |
| P6 | `results/cifar100_top1.csv`，或 `cifar100_summary.csv` | CIFAR-100 三个探针种子的汇总 |
| P7 | `results/geometry_metrics.csv`、`prototype_metrics.csv` | 几何指标及 COCO 原型，仅 val |
| P8 | `results/svd_energy.csv` | 图像与文本的能量和有效秩 |

```powershell
python -m analysis.run_svd --require-complete
python -m analysis.plot_svd --split val
python -m analysis.plot_svd --split test
python -m analysis.build_summary --require-complete
python -m pytest tests/test_svd.py -q
```

`run_svd` 默认验证官方划分 ID 顺序、COCO 标签和 caption 映射。收到部分特征时可省略 `--require-complete`，或用 `--model clip` / `--model siglip` 只处理对应模型。正式交付需要全量输入。主角度用 `--k` 设置，默认 10。图表按数据集、划分、模型、微调设置或模态输出，图号见输出目录下的 `svd_figures_val.csv` 和 `svd_figures_test.csv`。

正式结果使用组内交接包 `mmrep.zip` 的 128 份特征和原始 CSV。只有缺少上游原始表时，才需要用 P9 分支的展示值生成临时工作簿：

```powershell
python -m analysis.build_summary --p9-ref 313e3fab6372b155e741c6c120bf684c6a878b49
```

`summary` 保留主条件的两个数据集及 val/test，共 96 行。Flickr val 的 32 个弱强组合单独放在 `strength`。CIFAR-100 是独立测试集，同模型同设置的分数在主表仅作引用。P5 Recall 保持源口径 0–100，CIFAR、分类准确率和 SVD 能量存储为比例。数据来源精度见 `sources`，可用行和缺行计数见 `coverage`。P7 的 test 行和 Flickr 的原型列在实验设计中不适用。严格汇总要求原始 CSV 和适用项全部齐全。

## SVD 口径和文件

每个向量先按行做 L2 归一化，再分别对各模态减去本模态特征均值。图像输入为 N 张图，文本输入为 5N 条 caption，每张图提供相同数量的 caption。文本只从 clean 读取并保存一次，扰动条件使用同一文本子空间。

- `svd_energy.csv` 每个分组记录前 1/5/10/20/50 维的累计能量、90%/95% 阈值维数及有效秩。完整输入对应 128 行图像和 32 行文本。能量按 `s² / sum(s²)` 定义，有效秩为该能量分布熵的指数。跨模型描述同时使用占原始嵌入维度的比例。
- `svd_spectra.csv` 保留每一成分的奇异值、单项及累计能量。谱图采用对数纵轴。跨模型基线曲线使用相对维度作横轴。
- `subspace_angles.csv` 保存图像与对应 clean 文本的前 k 个右奇异向量空间之间的主角度，单位为度。0° 对应共用方向，90° 对应正交方向。低秩输入记录实际可用 k。
- `svd_coverage.json` 记录特征覆盖、统计行和官方划分验证状态。

使用假特征调试时，输入和所有输出放在独立路径：

```powershell
python -m tools.make_dummy_features --out features_dummy --n 24
python -m analysis.run_svd --features features_dummy --out results/p8_demo --skip-split-check --require-complete
python -m analysis.plot_svd --results results/p8_demo --out results/p8_demo/figures
```

该步骤验证文件契约和图表流程。实验判断使用真实上游结果。
