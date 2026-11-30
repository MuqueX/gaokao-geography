# e26-a 采集报告（2026 年地理卷）

采集子智能体：e26-a｜完成日期：2026-11-29｜仓库：`/workspace/gaokao-geography`

四份卷均经 WebSearch 核实真实存在且有可访问来源，全部双域名核验通过，证据先落盘至 `papers/2026/<卷别>/sources/`（首行 URL+访问日期），并通过 `scripts/validate.py`（4 文件 121 题，0 错误 0 警告）。

## 逐卷结论

| 年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026 北京卷 | 成功 | gaokaozhitongche.com、renrendoc.com、panqjy.cn（3） | 20（15 选择 + 5 综合，含 11 小问） | verified（三源逐题一致，答案键一致） | 综合/论述题全 `not_found` + `rubric: null`（仅参考答案与解析，无官方细则） | 通过：0 错误 0 警告 | 无；第二部分卷面未印各题分值，按规范不填 `score` 与 `total_score` |
| 2026 天津卷 | 成功 | gaokaozhitongche.com、21cnjy.com、xkw.com（3） | 18（15 选择 + 3 综合，含 9 小问） | verified（三源逐题一致，答案键 ACADC/BACDA/BDBCB 双源一致） | 综合题全 `not_found` + `rubric: null`（括注给分提示非官方细则） | 通过：0 错误 0 警告 | xkw.com 为动态页未取得静态文本，仅作题干旁证；双源要求已由前两源满足 |
| 2026 浙江卷（1月） | 成功 | gaokaozhitongche.com、21cnjy.com、ksft.cn（3） | 28（25 选择 + 3 综合，含 10 小问） | verified（卷头确认为 1 月选考，双源逐题一致，答案键一致） | 6 小问 `found`（二手逐点带分值采分点，已标注 21cnjy.com）；4 小问仅给总分按 `not_found` | 通过：0 错误 0 警告 | 无；21cnjy 版漏排第 21 题题干，已按高考直通车版补齐；细则为二手 OCR 转录，有个别讹误，照录并说明 |
| 2026 浙江卷（6月） | 成功 | gaokaozhitongche.com、renrendoc.com、sjds.net、21cnjy.com（4） | 28（25 选择 + 3 综合，含 10 小问） | verified（卷头确认为 6 月选考，四源逐题一致；答案键三源一致） | 综合题 10 小问全 `found`（二手逐点带分值采分点，已标注 21cnjy.com） | 通过：0 错误 0 警告 | 21cnjy.com 答案表第 8—15、21 题为错版（与题干不匹配），未采用，按 gaokaozhitongche/renrendoc/sjds 三源一致键录入并在 discrepancies 留痕；7cxk.com 返回 403 未归档 |

## 说明

- 浙江命名与分值严格按 `docs/ZHEJIANG.md`：1 月/6 月分文件，25×2=50 选择 + 26/27/28 共 50，`total_score: 100`。
- 北京卷原卷转录文本未印非选择题各题分值，按"找不到就留空"未填 `score`，不为凑满分人为分配。
- 评分细则严格按状态机：只有拿到逐点带分值的原文才 `found`，且标注"二手：来源名"；解析、答案要点一律不作为细则。
- 未修改 `docs/`、`INDEX.md`、`plan/`、其他年份文件；未 commit。
