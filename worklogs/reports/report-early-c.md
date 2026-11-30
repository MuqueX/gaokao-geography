# early-c 采集报告：上海 2020—2023 地理单科卷

年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有)
--- | --- | --- | --- | --- | --- | --- | ---
2020上海卷 | 部分 | zizzs.com、ttzyw.com、51jiaoxi.com | 32 | partial | 综合题12小问全部 not_found + rubric:null | 0错误0警告 | 上海考试院不公开原件，所获为第三方转载；参考答案仅 ttzyw.com 单源，题目级 verified:false；两版编号体系与 OCR 异文已记 discrepancies
2021上海卷 | 部分 | qq.com、bilibili.com | 32 | partial | 综合题12小问全部 not_found + rubric:null | 0错误0警告 | 网络回忆版题序（第2/4题对调）、选项（第1/7/19题）、分值（第26/28题）与答案（第23题建设用地/草地和林地、第26题冷锋/反气旋）冲突，分歧题 verified:false，已记 discrepancies
2022上海卷 | 部分 | bilibili.com、renrendoc.com | 32 | partial | 综合题12小问全部 not_found + rubric:null | 0错误0警告 | 网络回忆版选择题题序与第14题选项、综合题第26题地名（兴义/都匀/毕节 vs 兴义/东南城/西北城）冲突，分歧题 verified:false，已记 discrepancies
2023上海卷 | 部分 | qq.com、bilibili.com | 28 | partial | 综合题28小问全部 not_found + rubric:null | 0错误0警告 | 五大主题回忆版，各版均未标小问分值故不填 score；第17题实验步骤答案排印讹误（ADCI）、题号体系差异已记 discrepancies；renrendoc.com 一篇为错卷未采用

说明：四份均按“上海官方不公开原题、网络流传多为回忆版”如实降级为 partial，未把回忆版当作已核验真题；
证据已落盘至 papers/<年份>/上海卷/sources/（首行 URL + 访问日期 2026-11-29），未修改 docs/、INDEX.md、plan/，未 commit，未碰其他年份/省份文件。
