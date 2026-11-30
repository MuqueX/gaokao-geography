# zj-a 采集报告（2023 浙江卷）

年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)
--- | --- | --- | --- | --- | --- | --- | ---
2023 浙江卷（6月） | 成功 | jiaoyuwu.com、21cnjy.com、gaokaozhitongche.com、gk100.com | 35（选择 25＋综合 3 题/10 小问） | verified（双域名逐题一致，卷头确认自主命题非新课标卷） | 10 小问均 not_found（仅参考答案与解析，未获含得分点细则原文，rubric=null） | 0 错误、0 警告 | 无；gk100 答案键第 4 题排印为 D，经两份解析版与解析逻辑判定为 B，已记入 discrepancies
2023 浙江卷（1月） | 成功 | 21cnjy.com、985ks.com、zizzs.com | 35（选择 25＋综合 3 题/10 小问） | verified（双域名逐题一致，扫描卷头确认 1 月首考） | 10 小问 found（二手：21cnjy 解析版 [答案] 逐点标注分值，已注明非考试院原件） | 0 错误、0 警告 | 无；985ks「其它/其他」等异写已记入 discrepancies

证据落盘：papers/2023/浙江卷（6月）/sources/、papers/2023/浙江卷（1月）/sources/（含 SOURCES.md、原始 PDF/网页文本）；扫描版页面影印于对应 pages/。
数据文件：data/2023/浙江卷（6月）.yaml、data/2023/浙江卷（1月）.yaml。未 commit，未改 docs/、INDEX.md、plan/。
