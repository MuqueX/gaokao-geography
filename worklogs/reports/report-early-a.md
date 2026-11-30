# early-a 采集报告（北京、天津 2020—2023 地理单科卷）

格式：年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)

2020 北京卷 | 成功 | gaokzx.com、zizzs.com、xdf.cn | 29 | verified（双源逐题一致，答案三源一致） | 综合题 13 小问全部 not_found + rubric:null | 0 错误 0 警告 | —
2021 北京卷 | 成功 | renrendoc.com、21cnjy.com、book118.com、zizzs.com | 28 | verified（双源逐题一致，答案三源一致） | 综合题 13 小问全部 not_found + rubric:null | 0 错误 0 警告 | —
2022 北京卷 | 成功 | gaokzx.com、gaokaozhitongche.com、985ks.com、21cnjy.com | 27 | verified（双源逐题一致，答案三源一致） | 综合题 11 小问+论述题 1 全部 not_found + rubric:null；20 题官方仅给“表现水平—水平描述”四级表，无分值，不作细则 | 0 错误 0 警告 | —
2023 北京卷 | 成功 | gaokao.cn、zgkao.com、985ks.com、zizzs.com、21cnjy.com | 27 | verified（双源逐题一致，答案多源一致） | 综合题 12 小问全部 not_found + rubric:null | 0 错误 1 警告（原卷未印综合题分值，不填 score，与 2024 样例一致） | —
2020 天津卷 | 成功 | qq.com、ksft.cn、21cnjy.com | 25 | verified（双源逐题一致，答案多源一致） | 综合题 10 小问全部 not_found + rubric:null | 0 错误 0 警告 | —
2021 天津卷 | 成功 | qq.com、21cnjy.com、renrendoc.com | 24 | verified（双源逐题一致，答案多源一致） | 综合题 10 小问全部 not_found + rubric:null | 0 错误 0 警告 | —
2022 天津卷 | 成功 | eol.cn、gaokzx.com、renrendoc.com、21cnjy.com | 25 | verified（双源逐题一致，答案多源一致） | 综合题 10 小问全部 not_found + rubric:null | 0 错误 0 警告 | —
2023 天津卷 | 成功 | qq.com、mayiwenku.com | 24 | verified（双源逐题一致，答案多源一致） | 综合题 9 小问全部 not_found + rubric:null | 0 错误 0 警告 | —

合计：8 份全部成功录入，209 道题，全部通过 validate（0 错误，1 个分值告警）。全部综合题评分细则为 not_found + rubric:null，未以解析反推细则。所有来源均已真实访问并落盘至 `papers/<年份>/<卷别>/sources/`，首行记录 URL 与访问日期（2026-11-29）。

结构核对：
- 北京 2020—2023：第一部分 15×3=45；第二部分 5 题共 55 分。2020—2022 原卷印有各题/小问分值，照填；2023 原卷未印，不填 score。
- 天津 2020—2023：第Ⅰ卷 15×3=45；第Ⅱ卷 3 题共 55 分；各年份原卷均印有各题/小问分值，照填。

主要差异与更正（均已记入 verification.discrepancies）：
- 2021 北京：renrendoc.com 转录版第 18 题分值误作“3分”（应为 8 分）、答案处误作“19.（3分）”（应为 8 分）、20(2) 答案误写“第二次”（应为“第三次”），按 21cnjy.com 与 zizzs.com 更正。
- 2022 北京：20 题官方答案“表现水平—水平描述”表不含分值，按规范不作 rubric。
- 2023 北京：第 16 题采样日期转录在不同来源略有出入，以原卷 PDF 为准。
- 2020 天津：公众号转录版答案处误印“Ⅱ卷共3题，共45分”，按卷头更正为 55 分。
- 2023 天津：第 1 题选项顺序在重绘版中被重排，采用教师用卷版与 mayiwenku.com 一致顺序；教师用卷版导语“共30分”为讹误，按 45 分更正。
