# 工作过程归档（work-archive）

本目录归档真题采集过程中产生的**中间工作文件**，按用户要求一并上传留存。
这些文件是过程性资料，不是正式题库数据；正式数据一律以 `data/` 与 `papers/` 为准。

## 目录结构

| 子目录 | 内容 | 文件数 |
| --- | --- | --- |
| `guides/` | 采集作业指导书（6 份），记录各批次的采集规范与判定标准 | 6 |
| `zhejiang-backup/` | 浙江卷采集批次的备份（用户中途将范围改为东北后，该批成果从主线清理，此处留档） | 54 |
| `duplicate-2024/` | 2024 年共用卷重复条目的备份（吉林/黑龙江卷早期副本） | 2 |

## guides/ 指导书清单

- `COLLECTION_GUIDE.md`：第一批（浙江卷）采集作业指导书。
- `COLLECTION_GUIDE_BY_YEAR.md`：按年份泛化采集的通用指导书（未继续采用）。
- `COLLECTION_GUIDE_NATIONAL.md`：文综全国卷地理部分采集指导书（当前全国卷批次使用）。
- `COLLECTION_GUIDE_NORTHEAST.md`：东北卷采集指导书。
- `RUBRIC_GUIDE.md`：评分细则深挖指导书（三档判定法）。
- `RUBRIC_ROUND3_GUIDE.md`：评分细则第三轮与答案版本纠错指导书。

## 说明

- 浙江备份中的 YAML/证据文件未通过最终校验或被范围调整清理，仅作过程留档，**不参与** `scripts/validate.py`、`build_index.py`、`coverage.py` 的统计（这些脚本只扫描 `data/`）。
- 如需恢复浙江卷采集，可从本目录取回原始证据重新核验后按规范入库。
