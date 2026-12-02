# 图表一致性抽查

种子 42；抽查 10 个数字、10 张图；结果：通过。

数字按表分层随机抽取，覆盖 SVD/strength 等现有表；回查原始 CSV/XLSX 与报告 CSV 的格式化值。P8 到齐后抽查 5 张 P9、3 张 P8、P5/P7 各 1 张图。P9 图回查输入/输出哈希、坐标、首条 caption 和格式；上游图回查原始 CSV、生成脚本、图号、有效数据、分辨率与可用交付哈希，不声称重跑上游绘图。这不是对全部上游实验的科学结论验收。

- PASS alignment_uniformity row 8 align_cos ← `results/geometry_metrics.csv data row 29`
- PASS cifar100 row 7 top1_mean ← `results/cifar100_summary.csv data row 7`
- PASS drift row 294 std ← `results/drift_cosine.csv data row 197`
- PASS modality_gap row 36 gap ← `results/geometry_metrics.csv data row 33`
- PASS prototypes row 11 proto_dist_median ← `results/prototype_metrics.csv data row 2`
- PASS retrieval_retrieval_test row 42 i2t_R5 ← `results/retrieval_test.csv data row 48`
- PASS retrieval_retrieval_val row 7 t2i_R10 ← `results/retrieval_val.csv data row 21`
- PASS strength row 23 t2i_R1 ← `results/summary_table.xlsx#strength data row 32`
- PASS svd row 33 top10_energy ← `results/svd_energy.csv data row 22`
- PASS retrieval_retrieval_val row 50 i2t_R1 ← `results/retrieval_val.csv data row 6`
- PASS results/p9/figures/siglip_umap_settings_occl_flickr.png ← `results/p9/coordinates/siglip_umap_settings_occl_flickr.csv`
- PASS results/p9/figures/siglip_umap_settings_noise_coco.png ← `results/p9/coordinates/siglip_umap_settings_noise_coco.csv`
- PASS results/p9/figures/clip_umap_strength_pretrained_flickr.png ← `results/p9/coordinates/clip_umap_strength_pretrained_flickr.csv`
- PASS results/p9/figures/siglip_tsne_settings_noise_flickr.png ← `results/p9/coordinates/siglip_tsne_settings_noise_flickr.csv`
- PASS results/p9/figures/siglip_tsne_settings_occl_flickr.png ← `results/p9/coordinates/siglip_tsne_settings_occl_flickr.csv`
- PASS results/figs/p8/svd_perturbation_coco_test_clip_lit.png ← `results/svd_spectra.csv`
- PASS results/figs/p8/svd_perturbation_coco_val_clip_pretrained.png ← `results/svd_spectra.csv`
- PASS results/figs/p8/svd_perturbation_coco_test_siglip_lora_r8.png ← `results/svd_spectra.csv`
- PASS results/figs/p5_recall_flickr_test.png ← `results/retrieval_test.csv`
- PASS results/figs/strength_alignment.png ← `results/geometry_metrics.csv`

仍缺上游表格：无。后续到齐后重新运行本脚本。
