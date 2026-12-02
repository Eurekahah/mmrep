# 图注与观察

图号按文件路径稳定分配；同图 PNG/SVG/PDF 共用图号。P8 原有图号保留在索引的“上游图号”列，已有报告可继续引用。P9 二维投影只作定性辅助，原空间指标以 P7 为准。

## F001 — gantt

图注：gantt：组内上游已交付的图。

该图已存在于组内仓库，登记其原有文件路径供报告引用。

未提供可核对的数值 CSV，不能在此确认数值一致性。

文件：`docs/gantt.png`；来源：`docs/分工方案.md`。

## F002 — perturb_examples_clip

图注：perturb_examples_clip：组内上游已交付的图。

该图已存在于组内仓库，登记其原有文件路径供报告引用。

未提供可核对的数值 CSV，不能在此确认数值一致性。

文件：`docs/perturb_examples_clip.png`；来源：`configs/perturb.yaml;configs/models.yaml`。

## F003 — perturb_examples_siglip

图注：perturb_examples_siglip：组内上游已交付的图。

该图已存在于组内仓库，登记其原有文件路径供报告引用。

未提供可核对的数值 CSV，不能在此确认数值一致性。

文件：`docs/perturb_examples_siglip.png`；来源：`configs/perturb.yaml;configs/models.yaml`。

## F004 — alignment_uniformity_scatter

图注：alignment_uniformity_scatter：组内上游已交付的图。

对应来源记录中 gap 的范围为 0.8016 至 1.1021（沿用原始单位）。

对应来源记录中 align_cos 的范围为 0.6734 至 0.8855（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/alignment_uniformity_scatter.png`；来源：`results/geometry_metrics.csv`。

## F005 — modality_gap_bars

图注：modality_gap_bars：组内上游已交付的图。

对应来源记录中 gap 的范围为 0.8016 至 1.1021（沿用原始单位）。

对应来源记录中 align_cos 的范围为 0.6734 至 0.8855（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/modality_gap_bars.png`；来源：`results/geometry_metrics.csv`。

## F006 — norm_clip_coco_test_image

图注：norm_clip_coco_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.0662 至 10.6762（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_coco_test_image.png`；来源：`results/norm_stats.csv`。

## F007 — norm_clip_coco_test_text

图注：norm_clip_coco_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5703 至 8.0343（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_coco_test_text.png`；来源：`results/norm_stats.csv`。

## F008 — norm_clip_coco_val_image

图注：norm_clip_coco_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.0638 至 10.6723（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_coco_val_image.png`；来源：`results/norm_stats.csv`。

## F009 — norm_clip_coco_val_text

图注：norm_clip_coco_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5947 至 8.0654（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_coco_val_text.png`；来源：`results/norm_stats.csv`。

## F010 — norm_clip_flickr_test_image

图注：norm_clip_flickr_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 9.9166 至 10.5724（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_flickr_test_image.png`；来源：`results/norm_stats.csv`。

## F011 — norm_clip_flickr_test_text

图注：norm_clip_flickr_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5853 至 7.8706（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_flickr_test_text.png`；来源：`results/norm_stats.csv`。

## F012 — norm_clip_flickr_val_image

图注：norm_clip_flickr_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 9.9202 至 11.0512（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_flickr_val_image.png`；来源：`results/norm_stats.csv`。

## F013 — norm_clip_flickr_val_text

图注：norm_clip_flickr_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5680 至 7.8889（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_clip_flickr_val_text.png`；来源：`results/norm_stats.csv`。

## F014 — norm_siglip_coco_test_image

图注：norm_siglip_coco_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.6407 至 11.5032（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_coco_test_image.png`；来源：`results/norm_stats.csv`。

## F015 — norm_siglip_coco_test_text

图注：norm_siglip_coco_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.3216 至 18.5237（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_coco_test_text.png`；来源：`results/norm_stats.csv`。

## F016 — norm_siglip_coco_val_image

图注：norm_siglip_coco_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.6692 至 11.5043（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_coco_val_image.png`；来源：`results/norm_stats.csv`。

## F017 — norm_siglip_coco_val_text

图注：norm_siglip_coco_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.3583 至 18.5670（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_coco_val_text.png`；来源：`results/norm_stats.csv`。

## F018 — norm_siglip_flickr_test_image

图注：norm_siglip_flickr_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.3037 至 11.1687（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_flickr_test_image.png`；来源：`results/norm_stats.csv`。

## F019 — norm_siglip_flickr_test_text

图注：norm_siglip_flickr_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.0817 至 18.4038（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_flickr_test_text.png`；来源：`results/norm_stats.csv`。

## F020 — norm_siglip_flickr_val_image

图注：norm_siglip_flickr_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.3108 至 11.2396（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_flickr_val_image.png`；来源：`results/norm_stats.csv`。

## F021 — norm_siglip_flickr_val_text

图注：norm_siglip_flickr_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.1426 至 18.3866（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/norm_siglip_flickr_val_text.png`；来源：`results/norm_stats.csv`。

## F022 — p5_drift_image_coco_test

图注：p5_drift_image_coco_test：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.8231 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_image_coco_test.png`；来源：`results/drift_cosine.csv`。

## F023 — p5_drift_image_coco_val

图注：p5_drift_image_coco_val：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.8228 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_image_coco_val.png`；来源：`results/drift_cosine.csv`。

## F024 — p5_drift_image_flickr_test

图注：p5_drift_image_flickr_test：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.8091 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_image_flickr_test.png`；来源：`results/drift_cosine.csv`。

## F025 — p5_drift_image_flickr_val

图注：p5_drift_image_flickr_val：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.7061 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_image_flickr_val.png`；来源：`results/drift_cosine.csv`。

## F026 — p5_drift_text_coco_test

图注：p5_drift_text_coco_test：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.7845 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_text_coco_test.png`；来源：`results/drift_cosine.csv`。

## F027 — p5_drift_text_coco_val

图注：p5_drift_text_coco_val：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.7858 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_text_coco_val.png`；来源：`results/drift_cosine.csv`。

## F028 — p5_drift_text_flickr_test

图注：p5_drift_text_flickr_test：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.7685 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_text_flickr_test.png`；来源：`results/drift_cosine.csv`。

## F029 — p5_drift_text_flickr_val

图注：p5_drift_text_flickr_val：组内上游已交付的图。

对应来源记录中 mean 的范围为 0.7677 至 1.0000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drift_text_flickr_val.png`；来源：`results/drift_cosine.csv`。

## F030 — p5_drop_coco_test

图注：p5_drop_coco_test：组内上游已交付的图。

对应来源记录中 drop_pp 的范围为 2.4394 至 23.1826（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drop_coco_test.png`；来源：`results/retrieval_drop.csv`。

## F031 — p5_drop_coco_val

图注：p5_drop_coco_val：组内上游已交付的图。

对应来源记录中 drop_pp 的范围为 1.5509 至 24.0307（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drop_coco_val.png`；来源：`results/retrieval_drop.csv`。

## F032 — p5_drop_flickr_test

图注：p5_drop_flickr_test：组内上游已交付的图。

对应来源记录中 drop_pp 的范围为 0.8200 至 24.1000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drop_flickr_test.png`；来源：`results/retrieval_drop.csv`。

## F033 — p5_drop_flickr_val

图注：p5_drop_flickr_val：组内上游已交付的图。

对应来源记录中 drop_pp 的范围为 -0.2000 至 51.5000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_drop_flickr_val.png`；来源：`results/retrieval_drop.csv`。

## F034 — p5_recall_coco_test

图注：p5_recall_coco_test：组内上游已交付的图。

对应来源记录中 i2t_R1 的范围为 35.8643 至 76.8174（沿用原始单位）。

对应来源记录中 t2i_R1 的范围为 26.0824 至 59.0549（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_recall_coco_test.png`；来源：`results/retrieval_test.csv`。

## F035 — p5_recall_coco_val

图注：p5_recall_coco_val：组内上游已交付的图。

对应来源记录中 i2t_R1 的范围为 36.5913 至 75.6058（沿用原始单位）。

对应来源记录中 t2i_R1 的范围为 25.9451 至 57.7706（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_recall_coco_val.png`；来源：`results/retrieval_val.csv`。

## F036 — p5_recall_flickr_test

图注：p5_recall_flickr_test：组内上游已交付的图。

对应来源记录中 i2t_R1 的范围为 61.1000 至 91.8000（沿用原始单位）。

对应来源记录中 t2i_R1 的范围为 47.0600 至 78.5200（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_recall_flickr_test.png`；来源：`results/retrieval_test.csv`。

## F037 — p5_recall_flickr_val

图注：p5_recall_flickr_val：组内上游已交付的图。

对应来源记录中 i2t_R1 的范围为 33.2000 至 91.0000（沿用原始单位）。

对应来源记录中 t2i_R1 的范围为 28.7000 至 78.1800（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_recall_flickr_val.png`；来源：`results/retrieval_val.csv`。

## F038 — p5_strength_noise

图注：p5_strength_noise：组内上游已交付的图。

对应来源记录中 drop_pp 的范围为 -0.2000 至 27.7000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_strength_noise.png`；来源：`results/retrieval_drop.csv`。

## F039 — p5_strength_occl

图注：p5_strength_occl：组内上游已交付的图。

对应来源记录中 drop_pp 的范围为 1.0000 至 51.5000（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/p5_strength_occl.png`；来源：`results/retrieval_drop.csv`。

## F162 — svd_cumulative_energy_coco_test_clip_image

图注：CLIP 在 coco test 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 195（lora_r16）与 208（lit）之间。

前 50 维累计能量最小为 pretrained（0.6293），最大为 lora_r8（0.6374）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_test_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-02`。

## F163 — svd_cumulative_energy_coco_test_clip_text

图注：CLIP 在 coco test 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 118（lit）与 176（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.6504），最大为 lit（0.7444）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_test_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-04`。

## F164 — svd_cumulative_energy_coco_test_siglip_image

图注：SigLIP2 在 coco test 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 211（lora_r16）与 231（lit）之间。

前 50 维累计能量最小为 pretrained（0.5934），最大为 lora_r16（0.6087）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_test_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-06`。

## F165 — svd_cumulative_energy_coco_test_siglip_text

图注：SigLIP2 在 coco test 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 177（lit）与 219（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.5984），最大为 lit（0.6406）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_test_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-08`。

## F166 — svd_cumulative_energy_coco_val_clip_image

图注：CLIP 在 coco val 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 194（lora_r8）与 208（lit）之间。

前 50 维累计能量最小为 pretrained（0.6297），最大为 lora_r8（0.6378）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_val_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-02`。

## F167 — svd_cumulative_energy_coco_val_clip_text

图注：CLIP 在 coco val 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 118（lit）与 176（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.6500），最大为 lit（0.7433）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_val_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-04`。

## F168 — svd_cumulative_energy_coco_val_siglip_image

图注：SigLIP2 在 coco val 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 208（lora_r16）与 228（lit）之间。

前 50 维累计能量最小为 pretrained（0.5972），最大为 lora_r16（0.6130）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_val_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-06`。

## F169 — svd_cumulative_energy_coco_val_siglip_text

图注：SigLIP2 在 coco val 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 176（lit）与 218（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.5999），最大为 lit（0.6419）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_coco_val_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-08`。

## F170 — svd_cumulative_energy_flickr_test_clip_image

图注：CLIP 在 flickr test 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 172（lora_r8）与 181（lit）之间。

前 50 维累计能量最小为 pretrained（0.6309），最大为 lora_r8（0.6328）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_test_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-10`。

## F171 — svd_cumulative_energy_flickr_test_clip_text

图注：CLIP 在 flickr test 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 126（lit）与 174（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.6436），最大为 lit（0.7184）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_test_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-12`。

## F172 — svd_cumulative_energy_flickr_test_siglip_image

图注：SigLIP2 在 flickr test 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 175（lora_r16）与 191（lit）之间。

前 50 维累计能量最小为 pretrained（0.6222），最大为 lora_r16（0.6401）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_test_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-14`。

## F173 — svd_cumulative_energy_flickr_test_siglip_text

图注：SigLIP2 在 flickr test 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 169（lit）与 207（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.6155），最大为 lit（0.6500）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_test_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-16`。

## F174 — svd_cumulative_energy_flickr_val_clip_image

图注：CLIP 在 flickr val 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 172（lora_r16）与 182（lit）之间。

前 50 维累计能量最小为 pretrained（0.6327），最大为 lora_r8（0.6355）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_val_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-10`。

## F175 — svd_cumulative_energy_flickr_val_clip_text

图注：CLIP 在 flickr val 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 125（lit）与 176（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.6433），最大为 lit（0.7221）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_val_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-12`。

## F176 — svd_cumulative_energy_flickr_val_siglip_image

图注：SigLIP2 在 flickr val 的图像四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 175（lora_r16）与 192（lit）之间。

前 50 维累计能量最小为 pretrained（0.6214），最大为 lora_r16（0.6417）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_val_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-14`。

## F177 — svd_cumulative_energy_flickr_val_siglip_text

图注：SigLIP2 在 flickr val 的文本四设置的累计能量曲线。

达到 90% 累计能量所需维数介于 171（lit）与 210（pretrained）之间。

前 50 维累计能量最小为 pretrained（0.6152），最大为 lit（0.6540）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_cumulative_energy_flickr_val_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-16`。

## F178 — svd_eff_rank_coco_test_clip_image

图注：CLIP 在 coco test 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r8（28.19%），最大为 pretrained（29.49%）。

noise 的有效秩比例最小为 lora_r16（27.05%），最大为 pretrained（28.09%）。

occl 的有效秩比例最小为 lora_r8（27.86%），最大为 pretrained（29.26%）。

文件：`results/figs/p8/svd_eff_rank_coco_test_clip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-37`。

## F179 — svd_eff_rank_coco_test_clip_text

图注：CLIP 在 coco test 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（19.75%），最大为 pretrained（28.07%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_coco_test_clip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-38`。

## F180 — svd_eff_rank_coco_test_siglip_image

图注：SigLIP2 在 coco test 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r16（21.30%），最大为 pretrained（23.14%）。

noise 的有效秩比例最小为 lora_r16（19.87%），最大为 pretrained（20.91%）。

occl 的有效秩比例最小为 lora_r16（20.80%），最大为 pretrained（22.59%）。

文件：`results/figs/p8/svd_eff_rank_coco_test_siglip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-39`。

## F181 — svd_eff_rank_coco_test_siglip_text

图注：SigLIP2 在 coco test 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（19.54%），最大为 pretrained（22.71%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_coco_test_siglip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-40`。

## F182 — svd_eff_rank_coco_val_clip_image

图注：CLIP 在 coco val 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r8（28.18%），最大为 pretrained（29.51%）。

noise 的有效秩比例最小为 lora_r16（27.11%），最大为 pretrained（28.17%）。

occl 的有效秩比例最小为 lora_r8（27.75%），最大为 pretrained（29.00%）。

文件：`results/figs/p8/svd_eff_rank_coco_val_clip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-37`。

## F183 — svd_eff_rank_coco_val_clip_text

图注：CLIP 在 coco val 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（19.83%），最大为 pretrained（28.18%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_coco_val_clip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-38`。

## F184 — svd_eff_rank_coco_val_siglip_image

图注：SigLIP2 在 coco val 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r16（21.00%），最大为 pretrained（22.85%）。

noise 的有效秩比例最小为 lora_r16（19.52%），最大为 pretrained（20.57%）。

occl 的有效秩比例最小为 lora_r16（20.45%），最大为 pretrained（22.26%）。

文件：`results/figs/p8/svd_eff_rank_coco_val_siglip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-39`。

## F185 — svd_eff_rank_coco_val_siglip_text

图注：SigLIP2 在 coco val 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（19.48%），最大为 pretrained（22.62%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_coco_val_siglip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-40`。

## F186 — svd_eff_rank_flickr_test_clip_image

图注：CLIP 在 flickr test 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r8（28.30%），最大为 pretrained（28.80%）。

noise 的有效秩比例最小为 lora_r8（27.53%），最大为 pretrained（28.29%）。

occl 的有效秩比例最小为 lora_r8（27.79%），最大为 pretrained（27.99%）。

文件：`results/figs/p8/svd_eff_rank_flickr_test_clip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-41`。

## F187 — svd_eff_rank_flickr_test_clip_text

图注：CLIP 在 flickr test 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（21.60%），最大为 lora_r16（27.60%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_flickr_test_clip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-42`。

## F188 — svd_eff_rank_flickr_test_siglip_image

图注：SigLIP2 在 flickr test 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r16（18.89%），最大为 pretrained（20.53%）。

noise 的有效秩比例最小为 lora_r16（18.01%），最大为 pretrained（18.89%）。

occl 的有效秩比例最小为 lora_r16（18.90%），最大为 pretrained（20.47%）。

文件：`results/figs/p8/svd_eff_rank_flickr_test_siglip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-43`。

## F189 — svd_eff_rank_flickr_test_siglip_text

图注：SigLIP2 在 flickr test 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（18.54%），最大为 pretrained（20.78%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_flickr_test_siglip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-TEST-44`。

## F190 — svd_eff_rank_flickr_val_clip_image

图注：CLIP 在 flickr val 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r8（27.90%），最大为 pretrained（28.53%）。

noise 的有效秩比例最小为 lora_r16（27.09%），最大为 pretrained（27.97%）。

occl 的有效秩比例最小为 lora_r8（27.71%），最大为 pretrained（28.02%）。

文件：`results/figs/p8/svd_eff_rank_flickr_val_clip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-41`。

## F191 — svd_eff_rank_flickr_val_clip_text

图注：CLIP 在 flickr val 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（21.37%），最大为 pretrained（27.49%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_flickr_val_clip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-42`。

## F192 — svd_eff_rank_flickr_val_siglip_image

图注：SigLIP2 在 flickr val 的图像有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lora_r16（18.71%），最大为 pretrained（20.47%）。

noise 的有效秩比例最小为 lora_r16（17.90%），最大为 pretrained（18.86%）。

occl 的有效秩比例最小为 lora_r16（18.81%），最大为 pretrained（20.54%）。

文件：`results/figs/p8/svd_eff_rank_flickr_val_siglip_image.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-43`。

## F193 — svd_eff_rank_flickr_val_siglip_text

图注：SigLIP2 在 flickr val 的文本有效秩占嵌入维度的比例。

clean 的有效秩比例最小为 lit（18.34%），最大为 pretrained（21.00%）。

文本侧只统计 clean，图像扰动条件共用同一文本子空间。

纵轴是有效秩除以原始嵌入维度，各柱均使用同一模型的维度口径。

文件：`results/figs/p8/svd_eff_rank_flickr_val_siglip_text.png`；来源：`results/svd_energy.csv`。上游图号：`P8-VAL-44`。

## F194 — svd_perturbation_coco_test_clip_lit

图注：CLIP 在 coco test 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3251；noise: 0.3386；occl: 0.3255。

前 50 维累计能量：clean: 0.6293；noise: 0.6400；occl: 0.6319。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_clip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-21`。

## F195 — svd_perturbation_coco_test_clip_lora_r16

图注：CLIP 在 coco test 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3288；noise: 0.3408；occl: 0.3296。

前 50 维累计能量：clean: 0.6371；noise: 0.6471；occl: 0.6392。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_clip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-22`。

## F196 — svd_perturbation_coco_test_clip_lora_r8

图注：CLIP 在 coco test 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3282；noise: 0.3390；occl: 0.3289。

前 50 维累计能量：clean: 0.6374；noise: 0.6461；occl: 0.6391。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_clip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-23`。

## F197 — svd_perturbation_coco_test_clip_pretrained

图注：CLIP 在 coco test 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3251；noise: 0.3386；occl: 0.3255。

前 50 维累计能量：clean: 0.6293；noise: 0.6400；occl: 0.6319。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_clip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-24`。

## F198 — svd_perturbation_coco_test_siglip_lit

图注：SigLIP2 在 coco test 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2897；noise: 0.3156；occl: 0.2957。

前 50 维累计能量：clean: 0.5934；noise: 0.6175；occl: 0.5990。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_siglip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-25`。

## F199 — svd_perturbation_coco_test_siglip_lora_r16

图注：SigLIP2 在 coco test 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3051；noise: 0.3212；occl: 0.3098。

前 50 维累计能量：clean: 0.6087；noise: 0.6258；occl: 0.6148。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_siglip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-26`。

## F200 — svd_perturbation_coco_test_siglip_lora_r8

图注：SigLIP2 在 coco test 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3011；noise: 0.3201；occl: 0.3102。

前 50 维累计能量：clean: 0.6038；noise: 0.6241；occl: 0.6129。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_siglip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-27`。

## F201 — svd_perturbation_coco_test_siglip_pretrained

图注：SigLIP2 在 coco test 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2897；noise: 0.3156；occl: 0.2957。

前 50 维累计能量：clean: 0.5934；noise: 0.6175；occl: 0.5990。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_test_siglip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-28`。

## F202 — svd_perturbation_coco_val_clip_lit

图注：CLIP 在 coco val 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3260；noise: 0.3373；occl: 0.3287。

前 50 维累计能量：clean: 0.6297；noise: 0.6389；occl: 0.6331。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_clip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-21`。

## F203 — svd_perturbation_coco_val_clip_lora_r16

图注：CLIP 在 coco val 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3286；noise: 0.3398；occl: 0.3312。

前 50 维累计能量：clean: 0.6373；noise: 0.6462；occl: 0.6399。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_clip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-22`。

## F204 — svd_perturbation_coco_val_clip_lora_r8

图注：CLIP 在 coco val 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3280；noise: 0.3382；occl: 0.3304。

前 50 维累计能量：clean: 0.6378；noise: 0.6457；occl: 0.6399。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_clip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-23`。

## F205 — svd_perturbation_coco_val_clip_pretrained

图注：CLIP 在 coco val 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3260；noise: 0.3373；occl: 0.3287。

前 50 维累计能量：clean: 0.6297；noise: 0.6389；occl: 0.6331。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_clip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-24`。

## F206 — svd_perturbation_coco_val_siglip_lit

图注：SigLIP2 在 coco val 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2923；noise: 0.3185；occl: 0.2993。

前 50 维累计能量：clean: 0.5972；noise: 0.6211；occl: 0.6041。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_siglip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-25`。

## F207 — svd_perturbation_coco_val_siglip_lora_r16

图注：SigLIP2 在 coco val 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3075；noise: 0.3235；occl: 0.3139。

前 50 维累计能量：clean: 0.6130；noise: 0.6305；occl: 0.6197。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_siglip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-26`。

## F208 — svd_perturbation_coco_val_siglip_lora_r8

图注：SigLIP2 在 coco val 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3035；noise: 0.3215；occl: 0.3141。

前 50 维累计能量：clean: 0.6084；noise: 0.6284；occl: 0.6183。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_siglip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-27`。

## F209 — svd_perturbation_coco_val_siglip_pretrained

图注：SigLIP2 在 coco val 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2923；noise: 0.3185；occl: 0.2993。

前 50 维累计能量：clean: 0.5972；noise: 0.6211；occl: 0.6041。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_coco_val_siglip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-28`。

## F210 — svd_perturbation_flickr_test_clip_lit

图注：CLIP 在 flickr test 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3073；noise: 0.3101；occl: 0.3141。

前 50 维累计能量：clean: 0.6309；noise: 0.6382；occl: 0.6381。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_clip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-29`。

## F211 — svd_perturbation_flickr_test_clip_lora_r16

图注：CLIP 在 flickr test 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3038；noise: 0.3114；occl: 0.3047。

前 50 维累计能量：clean: 0.6313；noise: 0.6412；occl: 0.6380。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_clip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-30`。

## F212 — svd_perturbation_flickr_test_clip_lora_r8

图注：CLIP 在 flickr test 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3034；noise: 0.3098；occl: 0.3052。

前 50 维累计能量：clean: 0.6328；noise: 0.6428；occl: 0.6389。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_clip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-31`。

## F213 — svd_perturbation_flickr_test_clip_pretrained

图注：CLIP 在 flickr test 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3073；noise: 0.3101；occl: 0.3141。

前 50 维累计能量：clean: 0.6309；noise: 0.6382；occl: 0.6381。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_clip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-32`。

## F214 — svd_perturbation_flickr_test_siglip_lit

图注：SigLIP2 在 flickr test 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2929；noise: 0.3132；occl: 0.2906。

前 50 维累计能量：clean: 0.6222；noise: 0.6425；occl: 0.6228。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_siglip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-33`。

## F215 — svd_perturbation_flickr_test_siglip_lora_r16

图注：SigLIP2 在 flickr test 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3098；noise: 0.3199；occl: 0.3060。

前 50 维累计能量：clean: 0.6401；noise: 0.6526；occl: 0.6413。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_siglip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-34`。

## F216 — svd_perturbation_flickr_test_siglip_lora_r8

图注：SigLIP2 在 flickr test 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3032；noise: 0.3154；occl: 0.3017。

前 50 维累计能量：clean: 0.6336；noise: 0.6498；occl: 0.6377。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_siglip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-35`。

## F217 — svd_perturbation_flickr_test_siglip_pretrained

图注：SigLIP2 在 flickr test 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2929；noise: 0.3132；occl: 0.2906。

前 50 维累计能量：clean: 0.6222；noise: 0.6425；occl: 0.6228。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_test_siglip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-36`。

## F218 — svd_perturbation_flickr_val_clip_lit

图注：CLIP 在 flickr val 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3140；noise: 0.3158；occl: 0.3145。

前 50 维累计能量：clean: 0.6327；noise: 0.6397；occl: 0.6385。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_clip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-29`。

## F219 — svd_perturbation_flickr_val_clip_lora_r16

图注：CLIP 在 flickr val 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3095；noise: 0.3177；occl: 0.3067。

前 50 维累计能量：clean: 0.6346；noise: 0.6442；occl: 0.6396。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_clip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-30`。

## F220 — svd_perturbation_flickr_val_clip_lora_r8

图注：CLIP 在 flickr val 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3087；noise: 0.3151；occl: 0.3068。

前 50 维累计能量：clean: 0.6355；noise: 0.6447；occl: 0.6404。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_clip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-31`。

## F221 — svd_perturbation_flickr_val_clip_pretrained

图注：CLIP 在 flickr val 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3140；noise: 0.3158；occl: 0.3145。

前 50 维累计能量：clean: 0.6327；noise: 0.6397；occl: 0.6385。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_clip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-32`。

## F222 — svd_perturbation_flickr_val_siglip_lit

图注：SigLIP2 在 flickr val 的图像lit 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2960；noise: 0.3157；occl: 0.2919。

前 50 维累计能量：clean: 0.6214；noise: 0.6422；occl: 0.6224。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_siglip_lit.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-33`。

## F223 — svd_perturbation_flickr_val_siglip_lora_r16

图注：SigLIP2 在 flickr val 的图像lora_r16 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3130；noise: 0.3227；occl: 0.3075。

前 50 维累计能量：clean: 0.6417；noise: 0.6543；occl: 0.6429。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_siglip_lora_r16.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-34`。

## F224 — svd_perturbation_flickr_val_siglip_lora_r8

图注：SigLIP2 在 flickr val 的图像lora_r8 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.3069；noise: 0.3192；occl: 0.3046。

前 50 维累计能量：clean: 0.6341；noise: 0.6503；occl: 0.6382。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_siglip_lora_r8.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-35`。

## F225 — svd_perturbation_flickr_val_siglip_pretrained

图注：SigLIP2 在 flickr val 的图像pretrained 的 clean/noise/occl 累计能量曲线。

前 10 维累计能量：clean: 0.2960；noise: 0.3157；occl: 0.2919。

前 50 维累计能量：clean: 0.6214；noise: 0.6422；occl: 0.6224。

三个条件使用相同模型、设置和图像样本；曲线展示扰动后的谱分布变化，不据此判定原因。

文件：`results/figs/p8/svd_perturbation_flickr_val_siglip_pretrained.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-36`。

## F226 — svd_pretrained_coco_test_image

图注：CLIP 与 SigLIP2 pretrained 在 coco test 的图像按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 40.62%；siglip: 30.08%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6339；siglip: 0.6828。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_coco_test_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-17`。

## F227 — svd_pretrained_coco_test_text

图注：CLIP 与 SigLIP2 pretrained 在 coco test 的文本按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 34.38%；siglip: 28.52%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6559；siglip: 0.6966。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_coco_test_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-18`。

## F228 — svd_pretrained_coco_val_image

图注：CLIP 与 SigLIP2 pretrained 在 coco val 的图像按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 40.62%；siglip: 29.69%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6343；siglip: 0.6864。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_coco_val_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-17`。

## F229 — svd_pretrained_coco_val_text

图注：CLIP 与 SigLIP2 pretrained 在 coco val 的文本按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 34.38%；siglip: 28.39%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6556；siglip: 0.6982。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_coco_val_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-18`。

## F230 — svd_pretrained_flickr_test_image

图注：CLIP 与 SigLIP2 pretrained 在 flickr test 的图像按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 35.35%；siglip: 24.87%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6359；siglip: 0.7166。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_flickr_test_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-19`。

## F231 — svd_pretrained_flickr_test_text

图注：CLIP 与 SigLIP2 pretrained 在 flickr test 的文本按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 33.98%；siglip: 26.95%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6490；siglip: 0.7094。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_flickr_test_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-20`。

## F232 — svd_pretrained_flickr_val_image

图注：CLIP 与 SigLIP2 pretrained 在 flickr val 的图像按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 35.55%；siglip: 25.00%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6378；siglip: 0.7156。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_flickr_val_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-19`。

## F233 — svd_pretrained_flickr_val_text

图注：CLIP 与 SigLIP2 pretrained 在 flickr val 的文本按相对维度展示的累计能量曲线。

达到 90% 累计能量所需的维数占原始嵌入维度比例为：clip: 34.38%；siglip: 27.34%。

前 10% 嵌入维度的累计能量（按曲线线性插值）为：clip: 0.6486；siglip: 0.7082。

横轴按各模型的嵌入维度归一化；比较描述相对谱集中程度，不将差异归因于损失函数。

文件：`results/figs/p8/svd_pretrained_flickr_val_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-20`。

## F234 — svd_singular_value_coco_test_clip_image

图注：CLIP 在 coco test 的图像四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（8.8987），最大为 lora_r16（9.3256）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6293），最大为 lora_r8（0.6374）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_test_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-01`。

## F235 — svd_singular_value_coco_test_clip_text

图注：CLIP 在 coco test 的文本四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（18.4423），最大为 lit（22.1193）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6504），最大为 lit（0.7444）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_test_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-03`。

## F236 — svd_singular_value_coco_test_siglip_image

图注：SigLIP2 在 coco test 的图像四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（8.3299），最大为 lora_r16（8.4986）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.5934），最大为 lora_r16（0.6087）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_test_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-05`。

## F237 — svd_singular_value_coco_test_siglip_text

图注：SigLIP2 在 coco test 的文本四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（16.8375），最大为 lora_r16（17.6002）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.5984），最大为 lit（0.6406）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_test_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-07`。

## F238 — svd_singular_value_coco_val_clip_image

图注：CLIP 在 coco val 的图像四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（8.8515），最大为 lora_r16（9.2132）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6297），最大为 lora_r8（0.6378）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_val_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-01`。

## F239 — svd_singular_value_coco_val_clip_text

图注：CLIP 在 coco val 的文本四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（18.3287），最大为 lit（21.9457）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6500），最大为 lit（0.7433）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_val_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-03`。

## F240 — svd_singular_value_coco_val_siglip_image

图注：SigLIP2 在 coco val 的图像四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（8.3161），最大为 lora_r16（8.5012）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.5972），最大为 lora_r16（0.6130）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_val_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-05`。

## F241 — svd_singular_value_coco_val_siglip_text

图注：SigLIP2 在 coco val 的文本四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（17.0324），最大为 lora_r8（17.5360）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.5999），最大为 lit（0.6419）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_coco_val_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-07`。

## F242 — svd_singular_value_flickr_test_clip_image

图注：CLIP 在 flickr test 的图像四设置的中心化奇异值谱。

首个奇异值最小为 lora_r16（5.2215），最大为 pretrained（5.3984）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6309），最大为 lora_r8（0.6328）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_test_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-09`。

## F243 — svd_singular_value_flickr_test_clip_text

图注：CLIP 在 flickr test 的文本四设置的中心化奇异值谱。

首个奇异值最小为 lora_r8（11.9658），最大为 pretrained（14.6380）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6436），最大为 lit（0.7184）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_test_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-11`。

## F244 — svd_singular_value_flickr_test_siglip_image

图注：SigLIP2 在 flickr test 的图像四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（5.0381），最大为 lora_r16（5.1456）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6222），最大为 lora_r16（0.6401）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_test_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-13`。

## F245 — svd_singular_value_flickr_test_siglip_text

图注：SigLIP2 在 flickr test 的文本四设置的中心化奇异值谱。

首个奇异值最小为 lit（12.2169），最大为 pretrained（13.7082）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6155），最大为 lit（0.6500）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_test_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-TEST-15`。

## F246 — svd_singular_value_flickr_val_clip_image

图注：CLIP 在 flickr val 的图像四设置的中心化奇异值谱。

首个奇异值最小为 lora_r16（5.4502），最大为 pretrained（5.5002）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6327），最大为 lora_r8（0.6355）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_val_clip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-09`。

## F247 — svd_singular_value_flickr_val_clip_text

图注：CLIP 在 flickr val 的文本四设置的中心化奇异值谱。

首个奇异值最小为 lora_r8（12.3578），最大为 pretrained（14.4969）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6433），最大为 lit（0.7221）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_val_clip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-11`。

## F248 — svd_singular_value_flickr_val_siglip_image

图注：SigLIP2 在 flickr val 的图像四设置的中心化奇异值谱。

首个奇异值最小为 pretrained（5.2152），最大为 lora_r16（5.3788）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6214），最大为 lora_r16（0.6417）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_val_siglip_image.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-13`。

## F249 — svd_singular_value_flickr_val_siglip_text

图注：SigLIP2 在 flickr val 的文本四设置的中心化奇异值谱。

首个奇异值最小为 lit（12.3615），最大为 pretrained（13.3009）；纵轴采用对数刻度。

前 50 维累计能量最小为 pretrained（0.6152），最大为 lit（0.6540）。

四条曲线使用相同数据集、划分和 clean 条件；以上数值描述谱形状，不作微调效果的因果判定。

文件：`results/figs/p8/svd_singular_value_flickr_val_siglip_text.png`；来源：`results/svd_spectra.csv`。上游图号：`P8-VAL-15`。

## F040 — strength_alignment

图注：strength_alignment：组内上游已交付的图。

对应来源记录中 gap 的范围为 0.8073 至 1.1021（沿用原始单位）。

对应来源记录中 align_cos 的范围为 0.6747 至 0.8855（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/strength_alignment.png`；来源：`results/geometry_metrics.csv`。

## F041 — strength_modality_gap

图注：strength_modality_gap：组内上游已交付的图。

对应来源记录中 gap 的范围为 0.8073 至 1.1021（沿用原始单位）。

对应来源记录中 align_cos 的范围为 0.6747 至 0.8855（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/figs/strength_modality_gap.png`；来源：`results/geometry_metrics.csv`。

## F042 — loss

图注：loss：组内上游已交付的图。

对应来源记录中 loss 的范围为 0.1957 至 0.5475（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/lit_selfcheck/clip/loss.png`；来源：`results/lit_selfcheck/clip/epochs.csv`。

## F043 — loss

图注：loss：组内上游已交付的图。

对应来源记录中 loss 的范围为 0.5637 至 1.1160（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/lit_selfcheck/siglip/loss.png`；来源：`results/lit_selfcheck/siglip/epochs.csv`。

## F044 — norm_clip_coco_test_image

图注：norm_clip_coco_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.0662 至 10.6762（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_coco_test_image.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F045 — norm_clip_coco_test_text

图注：norm_clip_coco_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5703 至 7.8181（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_coco_test_text.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F046 — norm_clip_coco_val_image

图注：norm_clip_coco_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.0638 至 10.6723（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_coco_val_image.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F047 — norm_clip_coco_val_text

图注：norm_clip_coco_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5947 至 7.8427（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_coco_val_text.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F048 — norm_clip_flickr_test_image

图注：norm_clip_flickr_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 9.9166 至 10.5724（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_flickr_test_image.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F049 — norm_clip_flickr_test_text

图注：norm_clip_flickr_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5853 至 7.6146（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_flickr_test_text.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F050 — norm_clip_flickr_val_image

图注：norm_clip_flickr_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 9.9202 至 11.0512（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_flickr_val_image.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F051 — norm_clip_flickr_val_text

图注：norm_clip_flickr_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.5680 至 7.6063（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/clip-finetuned/figs/norm_clip_flickr_val_text.png`；来源：`results/p2_stages/clip-finetuned/norm_stats.csv`。

## F052 — norm_clip_coco_test_image

图注：norm_clip_coco_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.4355 至 10.6762（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_coco_test_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F053 — norm_clip_coco_test_text

图注：norm_clip_coco_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 8.0343 至 8.0343（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_coco_test_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F054 — norm_clip_coco_val_image

图注：norm_clip_coco_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.4131 至 10.6723（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_coco_val_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F055 — norm_clip_coco_val_text

图注：norm_clip_coco_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 8.0654 至 8.0654（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_coco_val_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F056 — norm_clip_flickr_test_image

图注：norm_clip_flickr_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.3574 至 10.5724（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_flickr_test_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F057 — norm_clip_flickr_test_text

图注：norm_clip_flickr_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.8706 至 7.8706（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_flickr_test_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F058 — norm_clip_flickr_val_image

图注：norm_clip_flickr_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.3704 至 11.0512（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_flickr_val_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F059 — norm_clip_flickr_val_text

图注：norm_clip_flickr_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 7.8889 至 7.8889（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_clip_flickr_val_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F060 — norm_siglip_coco_test_image

图注：norm_siglip_coco_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 11.1941 至 11.5032（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_coco_test_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F061 — norm_siglip_coco_test_text

图注：norm_siglip_coco_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 17.5180 至 17.5180（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_coco_test_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F062 — norm_siglip_coco_val_image

图注：norm_siglip_coco_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 11.2264 至 11.5043（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_coco_val_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F063 — norm_siglip_coco_val_text

图注：norm_siglip_coco_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 17.5685 至 17.5685（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_coco_val_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F064 — norm_siglip_flickr_test_image

图注：norm_siglip_flickr_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.9109 至 11.1687（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_flickr_test_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F065 — norm_siglip_flickr_test_text

图注：norm_siglip_flickr_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.8203 至 16.8203（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_flickr_test_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F066 — norm_siglip_flickr_val_image

图注：norm_siglip_flickr_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.9375 至 11.2396（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_flickr_val_image.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F067 — norm_siglip_flickr_val_text

图注：norm_siglip_flickr_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.9145 至 16.9145（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/pretrained/figs/norm_siglip_flickr_val_text.png`；来源：`results/p2_stages/pretrained/norm_stats.csv`。

## F068 — norm_siglip_coco_test_image

图注：norm_siglip_coco_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.6407 至 11.5032（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_coco_test_image.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F069 — norm_siglip_coco_test_text

图注：norm_siglip_coco_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.3216 至 18.5237（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_coco_test_text.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F070 — norm_siglip_coco_val_image

图注：norm_siglip_coco_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.6692 至 11.5043（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_coco_val_image.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F071 — norm_siglip_coco_val_text

图注：norm_siglip_coco_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.3583 至 18.5670（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_coco_val_text.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F072 — norm_siglip_flickr_test_image

图注：norm_siglip_flickr_test_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.3037 至 11.1687（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_flickr_test_image.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F073 — norm_siglip_flickr_test_text

图注：norm_siglip_flickr_test_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.0817 至 18.4038（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_flickr_test_text.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F074 — norm_siglip_flickr_val_image

图注：norm_siglip_flickr_val_image：组内上游已交付的图。

对应来源记录中 mean 的范围为 10.3108 至 11.2396（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_flickr_val_image.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F075 — norm_siglip_flickr_val_text

图注：norm_siglip_flickr_val_text：组内上游已交付的图。

对应来源记录中 mean 的范围为 16.1426 至 18.3866（沿用原始单位）。

此处描述来源记录的数值范围；因果解释和假设判定由 P8/P10 汇总。

文件：`results/p2_stages/siglip-finetuned/figs/norm_siglip_flickr_val_text.png`；来源：`results/p2_stages/siglip-finetuned/norm_stats.csv`。

## F076 — clip_tsne_conditions_lit_coco

图注：CLIP 在 coco val 的 conditions_lit 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/noise（65.23），最大的为 lit/occl（65.82）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_lit_coco.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lit_coco.csv`。

## F077 — clip_tsne_conditions_lit_coco_classes

图注：CLIP 在 coco val 的 conditions_lit 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_conditions_lit_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lit_coco.csv`。

## F078 — clip_tsne_conditions_lit_flickr

图注：CLIP 在 flickr val 的 conditions_lit 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/clean（75.85），最大的为 lit/noise（76.30）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_lit_flickr.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lit_flickr.csv`。

## F079 — clip_tsne_conditions_lora_r16_coco

图注：CLIP 在 coco val 的 conditions_lora_r16 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/occl（68.68），最大的为 lora_r16/clean（69.13）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_lora_r16_coco.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lora_r16_coco.csv`。

## F080 — clip_tsne_conditions_lora_r16_coco_classes

图注：CLIP 在 coco val 的 conditions_lora_r16 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_conditions_lora_r16_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lora_r16_coco.csv`。

## F081 — clip_tsne_conditions_lora_r16_flickr

图注：CLIP 在 flickr val 的 conditions_lora_r16 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/clean（80.69），最大的为 lora_r16/occl（80.82）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_lora_r16_flickr.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lora_r16_flickr.csv`。

## F082 — clip_tsne_conditions_lora_r8_coco

图注：CLIP 在 coco val 的 conditions_lora_r8 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r8/occl（70.55），最大的为 lora_r8/clean（70.59）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_lora_r8_coco.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lora_r8_coco.csv`。

## F083 — clip_tsne_conditions_lora_r8_coco_classes

图注：CLIP 在 coco val 的 conditions_lora_r8 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_conditions_lora_r8_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lora_r8_coco.csv`。

## F084 — clip_tsne_conditions_lora_r8_flickr

图注：CLIP 在 flickr val 的 conditions_lora_r8 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r8/clean（77.98），最大的为 lora_r8/occl（78.55）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_lora_r8_flickr.png`；来源：`results/p9/coordinates/clip_tsne_conditions_lora_r8_flickr.csv`。

## F085 — clip_tsne_conditions_pretrained_coco

图注：CLIP 在 coco val 的 conditions_pretrained 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/occl（68.70），最大的为 pretrained/noise（70.00）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_pretrained_coco.png`；来源：`results/p9/coordinates/clip_tsne_conditions_pretrained_coco.csv`。

## F086 — clip_tsne_conditions_pretrained_coco_classes

图注：CLIP 在 coco val 的 conditions_pretrained 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_conditions_pretrained_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_conditions_pretrained_coco.csv`。

## F087 — clip_tsne_conditions_pretrained_flickr

图注：CLIP 在 flickr val 的 conditions_pretrained 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（74.19），最大的为 pretrained/occl（75.87）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_conditions_pretrained_flickr.png`；来源：`results/p9/coordinates/clip_tsne_conditions_pretrained_flickr.csv`。

## F088 — clip_tsne_settings_clean_coco

图注：CLIP 在 coco val 的 settings_clean 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/clean（85.94），最大的为 pretrained/clean（86.32）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_settings_clean_coco.png`；来源：`results/p9/coordinates/clip_tsne_settings_clean_coco.csv`。

## F089 — clip_tsne_settings_clean_coco_classes

图注：CLIP 在 coco val 的 settings_clean 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_settings_clean_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_settings_clean_coco.csv`。

## F090 — clip_tsne_settings_clean_flickr

图注：CLIP 在 flickr val 的 settings_clean 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/clean（91.39），最大的为 lora_r16/clean（91.45）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_settings_clean_flickr.png`；来源：`results/p9/coordinates/clip_tsne_settings_clean_flickr.csv`。

## F091 — clip_tsne_settings_noise_coco

图注：CLIP 在 coco val 的 settings_noise 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/noise（87.03），最大的为 lit/noise（87.76）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_settings_noise_coco.png`；来源：`results/p9/coordinates/clip_tsne_settings_noise_coco.csv`。

## F092 — clip_tsne_settings_noise_coco_classes

图注：CLIP 在 coco val 的 settings_noise 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_settings_noise_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_settings_noise_coco.csv`。

## F093 — clip_tsne_settings_noise_flickr

图注：CLIP 在 flickr val 的 settings_noise 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（91.18），最大的为 lit/noise（91.22）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_settings_noise_flickr.png`；来源：`results/p9/coordinates/clip_tsne_settings_noise_flickr.csv`。

## F094 — clip_tsne_settings_occl_coco

图注：CLIP 在 coco val 的 settings_occl 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/occl（86.14），最大的为 pretrained/occl（86.78）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_settings_occl_coco.png`；来源：`results/p9/coordinates/clip_tsne_settings_occl_coco.csv`。

## F095 — clip_tsne_settings_occl_coco_classes

图注：CLIP 在 coco val 的 settings_occl 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_tsne_settings_occl_coco_classes.png`；来源：`results/p9/coordinates/clip_tsne_settings_occl_coco.csv`。

## F096 — clip_tsne_settings_occl_flickr

图注：CLIP 在 flickr val 的 settings_occl 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/occl（91.39），最大的为 lora_r16/occl（92.05）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_settings_occl_flickr.png`；来源：`results/p9/coordinates/clip_tsne_settings_occl_flickr.csv`。

## F097 — clip_tsne_strength_pretrained_flickr

图注：CLIP 在 flickr val 的 strength_pretrained 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/noise_hi（91.99），最大的为 pretrained/occl（94.36）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。黑色箭头表示所选图像从 clean 到该扰动强度的位移；文本坐标在各面板完全一致。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_tsne_strength_pretrained_flickr.png`；来源：`results/p9/coordinates/clip_tsne_strength_pretrained_flickr.csv`。

## F098 — clip_umap_conditions_lit_coco

图注：CLIP 在 coco val 的 conditions_lit 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/clean（17.30），最大的为 lit/noise（17.35）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_lit_coco.png`；来源：`results/p9/coordinates/clip_umap_conditions_lit_coco.csv`。

## F099 — clip_umap_conditions_lit_coco_classes

图注：CLIP 在 coco val 的 conditions_lit 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_conditions_lit_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_conditions_lit_coco.csv`。

## F100 — clip_umap_conditions_lit_flickr

图注：CLIP 在 flickr val 的 conditions_lit 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/clean（17.49），最大的为 lit/occl（17.51）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_lit_flickr.png`；来源：`results/p9/coordinates/clip_umap_conditions_lit_flickr.csv`。

## F101 — clip_umap_conditions_lora_r16_coco

图注：CLIP 在 coco val 的 conditions_lora_r16 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r16/occl（19.17），最大的为 lora_r16/clean（19.21）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_lora_r16_coco.png`；来源：`results/p9/coordinates/clip_umap_conditions_lora_r16_coco.csv`。

## F102 — clip_umap_conditions_lora_r16_coco_classes

图注：CLIP 在 coco val 的 conditions_lora_r16 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_conditions_lora_r16_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_conditions_lora_r16_coco.csv`。

## F103 — clip_umap_conditions_lora_r16_flickr

图注：CLIP 在 flickr val 的 conditions_lora_r16 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r16/clean（21.50），最大的为 lora_r16/occl（21.51）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_lora_r16_flickr.png`；来源：`results/p9/coordinates/clip_umap_conditions_lora_r16_flickr.csv`。

## F104 — clip_umap_conditions_lora_r8_coco

图注：CLIP 在 coco val 的 conditions_lora_r8 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r8/occl（18.67），最大的为 lora_r8/clean（18.74）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_lora_r8_coco.png`；来源：`results/p9/coordinates/clip_umap_conditions_lora_r8_coco.csv`。

## F105 — clip_umap_conditions_lora_r8_coco_classes

图注：CLIP 在 coco val 的 conditions_lora_r8 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_conditions_lora_r8_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_conditions_lora_r8_coco.csv`。

## F106 — clip_umap_conditions_lora_r8_flickr

图注：CLIP 在 flickr val 的 conditions_lora_r8 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r8/clean（17.07），最大的为 lora_r8/occl（17.11）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_lora_r8_flickr.png`；来源：`results/p9/coordinates/clip_umap_conditions_lora_r8_flickr.csv`。

## F107 — clip_umap_conditions_pretrained_coco

图注：CLIP 在 coco val 的 conditions_pretrained 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/clean（18.24），最大的为 pretrained/occl（18.30）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_pretrained_coco.png`；来源：`results/p9/coordinates/clip_umap_conditions_pretrained_coco.csv`。

## F108 — clip_umap_conditions_pretrained_coco_classes

图注：CLIP 在 coco val 的 conditions_pretrained 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_conditions_pretrained_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_conditions_pretrained_coco.csv`。

## F109 — clip_umap_conditions_pretrained_flickr

图注：CLIP 在 flickr val 的 conditions_pretrained 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（17.70），最大的为 pretrained/occl（17.79）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_conditions_pretrained_flickr.png`；来源：`results/p9/coordinates/clip_umap_conditions_pretrained_flickr.csv`。

## F110 — clip_umap_settings_clean_coco

图注：CLIP 在 coco val 的 settings_clean 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/clean（16.79），最大的为 pretrained/clean（16.85）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_settings_clean_coco.png`；来源：`results/p9/coordinates/clip_umap_settings_clean_coco.csv`。

## F111 — clip_umap_settings_clean_coco_classes

图注：CLIP 在 coco val 的 settings_clean 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_settings_clean_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_settings_clean_coco.csv`。

## F112 — clip_umap_settings_clean_flickr

图注：CLIP 在 flickr val 的 settings_clean 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r16/clean（18.23），最大的为 lit/clean（18.24）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_settings_clean_flickr.png`；来源：`results/p9/coordinates/clip_umap_settings_clean_flickr.csv`。

## F113 — clip_umap_settings_noise_coco

图注：CLIP 在 coco val 的 settings_noise 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（17.10），最大的为 lit/noise（17.22）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_settings_noise_coco.png`；来源：`results/p9/coordinates/clip_umap_settings_noise_coco.csv`。

## F114 — clip_umap_settings_noise_coco_classes

图注：CLIP 在 coco val 的 settings_noise 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_settings_noise_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_settings_noise_coco.csv`。

## F115 — clip_umap_settings_noise_flickr

图注：CLIP 在 flickr val 的 settings_noise 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/noise（17.80），最大的为 pretrained/noise（17.81）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_settings_noise_flickr.png`；来源：`results/p9/coordinates/clip_umap_settings_noise_flickr.csv`。

## F116 — clip_umap_settings_occl_coco

图注：CLIP 在 coco val 的 settings_occl 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r16/occl（16.88），最大的为 lit/occl（16.95）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_settings_occl_coco.png`；来源：`results/p9/coordinates/clip_umap_settings_occl_coco.csv`。

## F117 — clip_umap_settings_occl_coco_classes

图注：CLIP 在 coco val 的 settings_occl 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/clip_umap_settings_occl_coco_classes.png`；来源：`results/p9/coordinates/clip_umap_settings_occl_coco.csv`。

## F118 — clip_umap_settings_occl_flickr

图注：CLIP 在 flickr val 的 settings_occl 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/occl（15.10），最大的为 lit/occl（15.10）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_settings_occl_flickr.png`；来源：`results/p9/coordinates/clip_umap_settings_occl_flickr.csv`。

## F119 — clip_umap_strength_pretrained_flickr

图注：CLIP 在 flickr val 的 strength_pretrained 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/noise_hi（17.06），最大的为 pretrained/occl_hi（17.37）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。黑色箭头表示所选图像从 clean 到该扰动强度的位移；文本坐标在各面板完全一致。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/clip_umap_strength_pretrained_flickr.png`；来源：`results/p9/coordinates/clip_umap_strength_pretrained_flickr.csv`。

## F120 — siglip_tsne_conditions_lit_coco

图注：SIGLIP 在 coco val 的 conditions_lit 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/occl（69.11），最大的为 lit/clean（69.65）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_lit_coco.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lit_coco.csv`。

## F121 — siglip_tsne_conditions_lit_coco_classes

图注：SIGLIP 在 coco val 的 conditions_lit 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_conditions_lit_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lit_coco.csv`。

## F122 — siglip_tsne_conditions_lit_flickr

图注：SIGLIP 在 flickr val 的 conditions_lit 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lit/noise（75.59），最大的为 lit/occl（76.33）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_lit_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lit_flickr.csv`。

## F123 — siglip_tsne_conditions_lora_r16_coco

图注：SIGLIP 在 coco val 的 conditions_lora_r16 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/occl（70.27），最大的为 lora_r16/noise（70.44）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_lora_r16_coco.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lora_r16_coco.csv`。

## F124 — siglip_tsne_conditions_lora_r16_coco_classes

图注：SIGLIP 在 coco val 的 conditions_lora_r16 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_conditions_lora_r16_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lora_r16_coco.csv`。

## F125 — siglip_tsne_conditions_lora_r16_flickr

图注：SIGLIP 在 flickr val 的 conditions_lora_r16 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/clean（79.08），最大的为 lora_r16/occl（80.72）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_lora_r16_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lora_r16_flickr.csv`。

## F126 — siglip_tsne_conditions_lora_r8_coco

图注：SIGLIP 在 coco val 的 conditions_lora_r8 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r8/occl（68.86），最大的为 lora_r8/noise（69.15）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_lora_r8_coco.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lora_r8_coco.csv`。

## F127 — siglip_tsne_conditions_lora_r8_coco_classes

图注：SIGLIP 在 coco val 的 conditions_lora_r8 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_conditions_lora_r8_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lora_r8_coco.csv`。

## F128 — siglip_tsne_conditions_lora_r8_flickr

图注：SIGLIP 在 flickr val 的 conditions_lora_r8 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r8/occl（78.23），最大的为 lora_r8/clean（79.31）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_lora_r8_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_lora_r8_flickr.csv`。

## F129 — siglip_tsne_conditions_pretrained_coco

图注：SIGLIP 在 coco val 的 conditions_pretrained 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/occl（68.00），最大的为 pretrained/clean（68.53）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_pretrained_coco.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_pretrained_coco.csv`。

## F130 — siglip_tsne_conditions_pretrained_coco_classes

图注：SIGLIP 在 coco val 的 conditions_pretrained 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_conditions_pretrained_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_pretrained_coco.csv`。

## F131 — siglip_tsne_conditions_pretrained_flickr

图注：SIGLIP 在 flickr val 的 conditions_pretrained 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（71.55），最大的为 pretrained/occl（72.01）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_conditions_pretrained_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_conditions_pretrained_flickr.csv`。

## F132 — siglip_tsne_settings_clean_coco

图注：SIGLIP 在 coco val 的 settings_clean 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/clean（86.99），最大的为 lit/clean（87.18）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_settings_clean_coco.png`；来源：`results/p9/coordinates/siglip_tsne_settings_clean_coco.csv`。

## F133 — siglip_tsne_settings_clean_coco_classes

图注：SIGLIP 在 coco val 的 settings_clean 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_settings_clean_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_settings_clean_coco.csv`。

## F134 — siglip_tsne_settings_clean_flickr

图注：SIGLIP 在 flickr val 的 settings_clean 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r8/clean（92.22），最大的为 pretrained/clean（92.29）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_settings_clean_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_settings_clean_flickr.csv`。

## F135 — siglip_tsne_settings_noise_coco

图注：SIGLIP 在 coco val 的 settings_noise 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（86.98），最大的为 lora_r16/noise（87.14）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_settings_noise_coco.png`；来源：`results/p9/coordinates/siglip_tsne_settings_noise_coco.csv`。

## F136 — siglip_tsne_settings_noise_coco_classes

图注：SIGLIP 在 coco val 的 settings_noise 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_settings_noise_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_settings_noise_coco.csv`。

## F137 — siglip_tsne_settings_noise_flickr

图注：SIGLIP 在 flickr val 的 settings_noise 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/noise（90.57），最大的为 lit/noise（90.66）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_settings_noise_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_settings_noise_flickr.csv`。

## F138 — siglip_tsne_settings_occl_coco

图注：SIGLIP 在 coco val 的 settings_occl 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 lora_r16/occl（87.95），最大的为 lit/occl（88.21）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_settings_occl_coco.png`；来源：`results/p9/coordinates/siglip_tsne_settings_occl_coco.csv`。

## F139 — siglip_tsne_settings_occl_coco_classes

图注：SIGLIP 在 coco val 的 settings_occl 联合 TSNE 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_tsne_settings_occl_coco_classes.png`；来源：`results/p9/coordinates/siglip_tsne_settings_occl_coco.csv`。

## F140 — siglip_tsne_settings_occl_flickr

图注：SIGLIP 在 flickr val 的 settings_occl 联合 TSNE 投影。

本图二维图文质心距离最小的面板是 pretrained/occl（90.18），最大的为 lora_r16/occl（90.33）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_tsne_settings_occl_flickr.png`；来源：`results/p9/coordinates/siglip_tsne_settings_occl_flickr.csv`。

## F141 — siglip_umap_conditions_lit_coco

图注：SIGLIP 在 coco val 的 conditions_lit 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/clean（15.35），最大的为 lit/noise（15.38）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_lit_coco.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lit_coco.csv`。

## F142 — siglip_umap_conditions_lit_coco_classes

图注：SIGLIP 在 coco val 的 conditions_lit 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_conditions_lit_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lit_coco.csv`。

## F143 — siglip_umap_conditions_lit_flickr

图注：SIGLIP 在 flickr val 的 conditions_lit 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/occl（18.59），最大的为 lit/noise（18.64）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_lit_flickr.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lit_flickr.csv`。

## F144 — siglip_umap_conditions_lora_r16_coco

图注：SIGLIP 在 coco val 的 conditions_lora_r16 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r16/clean（16.69），最大的为 lora_r16/occl（16.76）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_lora_r16_coco.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lora_r16_coco.csv`。

## F145 — siglip_umap_conditions_lora_r16_coco_classes

图注：SIGLIP 在 coco val 的 conditions_lora_r16 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_conditions_lora_r16_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lora_r16_coco.csv`。

## F146 — siglip_umap_conditions_lora_r16_flickr

图注：SIGLIP 在 flickr val 的 conditions_lora_r16 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r16/noise（17.66），最大的为 lora_r16/occl（17.77）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_lora_r16_flickr.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lora_r16_flickr.csv`。

## F147 — siglip_umap_conditions_lora_r8_coco

图注：SIGLIP 在 coco val 的 conditions_lora_r8 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r8/noise（15.82），最大的为 lora_r8/clean（15.83）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_lora_r8_coco.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lora_r8_coco.csv`。

## F148 — siglip_umap_conditions_lora_r8_coco_classes

图注：SIGLIP 在 coco val 的 conditions_lora_r8 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_conditions_lora_r8_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lora_r8_coco.csv`。

## F149 — siglip_umap_conditions_lora_r8_flickr

图注：SIGLIP 在 flickr val 的 conditions_lora_r8 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r8/occl（16.23），最大的为 lora_r8/clean（16.33）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_lora_r8_flickr.png`；来源：`results/p9/coordinates/siglip_umap_conditions_lora_r8_flickr.csv`。

## F150 — siglip_umap_conditions_pretrained_coco

图注：SIGLIP 在 coco val 的 conditions_pretrained 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/clean（16.25），最大的为 pretrained/occl（16.26）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_pretrained_coco.png`；来源：`results/p9/coordinates/siglip_umap_conditions_pretrained_coco.csv`。

## F151 — siglip_umap_conditions_pretrained_coco_classes

图注：SIGLIP 在 coco val 的 conditions_pretrained 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_conditions_pretrained_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_conditions_pretrained_coco.csv`。

## F152 — siglip_umap_conditions_pretrained_flickr

图注：SIGLIP 在 flickr val 的 conditions_pretrained 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/occl（15.23），最大的为 pretrained/clean（15.27）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_conditions_pretrained_flickr.png`；来源：`results/p9/coordinates/siglip_umap_conditions_pretrained_flickr.csv`。

## F153 — siglip_umap_settings_clean_coco

图注：SIGLIP 在 coco val 的 settings_clean 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/clean（16.64），最大的为 lit/clean（16.66）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_settings_clean_coco.png`；来源：`results/p9/coordinates/siglip_umap_settings_clean_coco.csv`。

## F154 — siglip_umap_settings_clean_coco_classes

图注：SIGLIP 在 coco val 的 settings_clean 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_settings_clean_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_settings_clean_coco.csv`。

## F155 — siglip_umap_settings_clean_flickr

图注：SIGLIP 在 flickr val 的 settings_clean 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 pretrained/clean（16.56），最大的为 lora_r8/clean（16.56）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_settings_clean_flickr.png`；来源：`results/p9/coordinates/siglip_umap_settings_clean_flickr.csv`。

## F156 — siglip_umap_settings_noise_coco

图注：SIGLIP 在 coco val 的 settings_noise 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/noise（16.44），最大的为 pretrained/noise（16.44）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_settings_noise_coco.png`；来源：`results/p9/coordinates/siglip_umap_settings_noise_coco.csv`。

## F157 — siglip_umap_settings_noise_coco_classes

图注：SIGLIP 在 coco val 的 settings_noise 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_settings_noise_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_settings_noise_coco.csv`。

## F158 — siglip_umap_settings_noise_flickr

图注：SIGLIP 在 flickr val 的 settings_noise 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lora_r8/noise（16.78），最大的为 lit/noise（16.79）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_settings_noise_flickr.png`；来源：`results/p9/coordinates/siglip_umap_settings_noise_flickr.csv`。

## F159 — siglip_umap_settings_occl_coco

图注：SIGLIP 在 coco val 的 settings_occl 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/occl（16.57），最大的为 pretrained/occl（16.58）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_settings_occl_coco.png`；来源：`results/p9/coordinates/siglip_umap_settings_occl_coco.csv`。

## F160 — siglip_umap_settings_occl_coco_classes

图注：SIGLIP 在 coco val 的 settings_occl 联合 UMAP 投影。

采样图像中最多的三个类别（COCO 类别 ID）及数量为：0: 333、60: 48、6: 34。

同一类别的图像与首条文本使用相同颜色；只给数量最多的十类着色，其余点为灰色。

类别标签随图像 ID 固定，所有面板使用同一批样本。

文件：`results/p9/figures/siglip_umap_settings_occl_coco_classes.png`；来源：`results/p9/coordinates/siglip_umap_settings_occl_coco.csv`。

## F161 — siglip_umap_settings_occl_flickr

图注：SIGLIP 在 flickr val 的 settings_occl 联合 UMAP 投影。

本图二维图文质心距离最小的面板是 lit/occl（17.36），最大的为 lora_r8/occl（17.36）；这些数值仅描述本投影。

每个面板显示同一批 1000 张图像及其首条文本，灰线连接固定抽取的 30 对图文。

二维距离受降维影响，不能替代原始嵌入的模态间隙，也不能跨图或跨模型比较大小。

文件：`results/p9/figures/siglip_umap_settings_occl_flickr.png`；来源：`results/p9/coordinates/siglip_umap_settings_occl_flickr.csv`。
