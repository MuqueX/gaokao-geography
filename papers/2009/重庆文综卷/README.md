# 2009 年重庆文综卷文综地理 · 采集记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
|---|---|---|---|
| zy.21cnjy.com | https://zy.21cnjy.com/702089 | 2026-11-30 | 主源：题干、题号、选项、分值、参考答案与解析（curl 500，WebFetch 渲染） |
| renrendoc.com | https://m.renrendoc.com/paper/309851274.html | 2026-11-30 | 独立复核；提供综合题 36(4) 答案 |
| qingsuyun.com | https://www.qingsuyun.com/lib/d/600120370003000500060075/ | 2026-11-30 | 第 1～11 题答案独立复核 |
| dili.chazidian.com | https://dili.chazidian.com/s45690 | 2026-11-30 | 搜索结果佐证第 1 题答案为 B |
| examcoo.com.cn | https://examcoo.com.cn/editor/do/view/id/106107 | 2026-11-30 | 任务指定来源；WebFetch 未渲染正文、curl 502，未能取得文本 |

原始页面保存在 `sources/`（`*.html` 为 curl 下载所得，`*.txt` 为摘录文本，首行注明 URL）。

## 验证结论

三个不同注册域名的同名试卷文本逐题比对：第 1～11 题题干、选项、答案一致；
综合题 36（36 分）与 39(4)(5)(6)（8+6+6=20 分）小问与分值一致。判定 `verification.status: verified`。
地理部分按原卷文综题号录入：选择题 1～11（44 分）+ 综合题 36、39 的地理小问（56 分），满分 100 分。
第 1 题存在单源录入错误（答案栏 D 与同页解析结论 B 矛盾），按多数来源取 B，已在 YAML 中说明。

## 评分细则

未找到含得分点与分值的官方评分细则原文；综合题各小问一律 `rubric_status: not_found`、`rubric: null`。

## 版权声明

试题版权归原命题机构及相关版权方所有。本库仅作学习研究用途的整理与索引，不主张任何版权。
