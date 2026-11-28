# 收录索引

> 本文件由 `scripts/build_index.py` 自动生成，请勿手动编辑。
> 运行 `python3 scripts/build_index.py` 可重新生成本表。

## 总览

| 指标 | 数值 |
| --- | --- |
| 试卷总数 | 0 |
| 覆盖年份数 | 0 |
| 覆盖地区数 | 0 |
| 题目总数（含小问） | 0 |
| 评分细则已收录 | 0 |
| 评分细则明确缺失 | 0 |
| 评分细则待核查 | 0 |
| 已逐字核验题目 | 0 |

## 当前状态

暂无已录入的试卷数据。仓库已完成规范、模板与校验工具，可按以下步骤开始录入：

```bash
cp templates/paper.yaml data/2024/全国甲卷.yaml
python3 scripts/validate.py
python3 scripts/build_index.py
```

录入要求见 [CONTRIBUTING.md](CONTRIBUTING.md)，字段说明见 [docs/DATA_SPEC.md](docs/DATA_SPEC.md)。
