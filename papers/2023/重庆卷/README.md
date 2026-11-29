# 2023 年重庆卷地理：来源与核验记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| yeyulingfeng.com | https://www.yeyulingfeng.com/wendang/84966.html | 2026-11-29 | 题干、选项、答案、解析原文（学科网解析卷 11 页文字转录） |
| 21cnjy.com | https://zy.21cnjy.com/21969496 | 2026-11-29 | 题干、答案与综合题小问独立复核 |
| mp.weixin.qq.com | https://mp.weixin.qq.com/s?__biz=MzI0OTQ1MTg5MQ==&mid=2247493591&idx=6&sn=33e5d551ea4bef4f261c52055ce6d077 | 2026-11-29 | 选择题 1～15 答案与综合题答案复核 |
| mp.weixin.qq.com | http://mp.weixin.qq.com/s?__biz=MzI0OTcxNzg3MQ==&mid=2247531154&idx=1&sn=ea370ff082aa64598ab8f2cb26df0421 | 2026-11-29 | 综合题 16、17 答案复核 |
| cdn.zizzs.com | https://cdn.zizzs.com/zixunzhan/202310/587c6908-afc9-4930-ae0c-a6a63d49e822.pdf | 2026-11-29 | 检索发现误标来源，核对后剔除，未采用 |
| m.book118.com | https://m.book118.com/html/2024/0118/8061104024006027.shtm | 2026-11-29 | 同源误标来源，未采用 |

原始网页文本见 `sources/*.txt`（首行记录 URL 与访问日期），原始 HTML 见 `sources/*_raw.html`。

## 核验结论

- 试卷结构：选择题 15×3=45 分；非选择题 16～18 题共 55 分；合计 100 分，考试时间 75 分钟。
- 答案：1 D、2 B、3 A、4 B、5 C、6 A、7 B、8 D、9 D、10 B、11 C、12 C、13 A、14 D、15 C。
  四个独立来源（yeyulingfeng、21cnjy、两个微信公众号）逐题一致。
- **误标来源剔除**：cdn.zizzs.com 的 PDF 题名为“2023 年重庆市高考地理答案及解析”，但正文为“上海环城游憩带、大气河、高端航运服务业”试题；
  book118 同源文档同样误标。已下载核验后判定不符，相关 PDF 与页面图已从本目录删除。
- 2023 年 4 月重庆市适应性考试（黑河 TDS、糜棱岩金矿、黄河下游滩区）被部分网站误标为 6 月高考真题，未采用。
- 未找到各综合题小问的分值，故各小问不填 `score`。
- 未找到含得分点与分值的官方评分细则，综合题各小问均标 `rubric_status: not_found`。
- 未找到可直接下载的正确原卷 PDF，故无 `pages/` 页面图，图中信息以文字描述保留，`completeness: partial`。

## 版权声明

本题库为高考地理真题的整理与学习用途归档，题目与解析版权归原作者及原发布方所有。
上述来源均为公开可访问网页，仅保留核验所必需的文本片段；如有版权异议，请联系仓库维护者删除。
