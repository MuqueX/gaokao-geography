# early-sh 采集报告：2015—2019 上海地理卷

卷种核实结论（WebSearch 核实）：2015、2016 为“普通高等学校招生全国统一考试（上海卷）地理（文科使用）”，150 分／120 分钟，选择题 60＋综合分析题 90（含选做 A/B 组各 10）；2017 起改为“上海市普通高中学业水平等级性考试 地理”，100 分／60 分钟，选择题 40＋综合分析题 60。上海考试院不公开官方原题，五卷均仅得第三方转载，按铁律一律 partial。

| 年份卷别 | 状态 | 来源域名(≥2) | 题数 | 验证状态 | rubric情况 | validate结果 | 失败原因(如有) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2015上海卷 | 部分 | sinomaps.com、21cnjy.com、mp.weixin.qq.com | 48 | partial | 18 小问 not_found + rubric:null | 0 错误 0 警告 | 上海考试院不公开原件，仅第三方高清重绘/转载；按任务要求不标 verified |
| 2016上海卷 | 部分 | 21cnjy.com、blog.sina.com.cn | 51 | partial | 21 小问 not_found + rubric:null | 0 错误 0 警告 | 仅第三方转载；卷头“A/B 两组分值不同”与正文两组各 10 分矛盾，已记 discrepancies |
| 2017上海卷 | 部分 | bodocs.net、huixiang.com | 32 | partial | 12 小问 not_found + rubric:null | 0 错误 0 警告 | 仅第三方转载；第 32 题网页预览截断（已标 verified:false），无官方评分细则 |
| 2018上海卷 | 部分 | pptku.net、huixiang.com、mp.weixin.qq.com | 32 | partial | 12 小问 not_found + rubric:null | 0 错误 0 警告 | 微信“真卷”答案键第 2/5 题与两源冲突、第 5 题选项序冲突，均标 verified:false；页眉“考试院保留版权”为第三方公众号转载，非官方发布 |
| 2019上海卷 | 部分 | huixiang.com、21cnjy.com、mp.weixin.qq.com | 32 | partial | 12 小问 not_found + rubric:null | 0 错误 0 警告 | 仅第三方转载；第 12 题解析自相矛盾、第 19 题选项两源均有重复讹误，标 verified:false |

说明：题数为 validate.py 统计的叶子题数（含综合题小问）。证据已落盘至 `papers/<年>/上海卷/sources/<域名>.txt`（首行 URL＋访问日期）及 SOURCES.md；2015 另归档 sinomaps.com 原始 PDF。未修改 docs/、INDEX.md、plan/ 及其他年份/省份文件，未 commit。
