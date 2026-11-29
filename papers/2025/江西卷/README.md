# 2025 江西卷地理 · 证据归档

## 来源表（均已实际访问，2026-11-29）

| 域名 | 标题 | URL | 用途 | 归档文件 |
| --- | --- | --- | --- | --- |
| renrendoc.com | 2025年江西省高考地理试卷（含答案与解析） | https://www.renrendoc.com/paper/487111784.html | 题干、选项、答案、解析 | `sources/renrendoc.com.txt` |
| gaokaozhitongche.com | 2025江西高考(新高考Ⅰ卷)地理真题及参考答案 | https://app.gaokaozhitongche.com/newsexam/h/aDBv4OWD | 题干、选项、答案 | `sources/gaokaozhitongche.com.txt` |
| gaokaozhitongche.com | 2025年江西省高考地理真题（原卷 PDF） | https://img.gaokaozhitongche.com/resource/pdf/paper/202509/20250924024311_VYrQFl.pdf | 原卷题号与结构 | `sources/gaokaozhitongche.com-1.pdf` |
| mp.weixin.qq.com | 2025年高考地理江西卷及官方答案 | http://mp.weixin.qq.com/s?__biz=MzE5MTgwOTQ5NA==&mid=2247487185&idx=1&sn=c317f69d738ac1c3a34259af45bb5fbf | 原卷题号、答案、综合题分值 | `sources/mp.weixin.qq.com.txt` |
| mp.weixin.qq.com | 2025年江西省普通高中学业水平选择性考试地理真题(整理版) | http://mp.weixin.qq.com/s?__biz=Mzk4ODE0MzY4NQ==&mid=2247487074&idx=1&sn=f5dff7ac558f748d4de9e37396ab4dc0 | 题干、答案交叉核对 | （同域，摘要见 SOURCES.md） |
| zizzs.com | 2025年江西省高考地理试题(考生回忆版) | https://www.zizzs.com/gk/gaokao/201501.html | 综合题各小问分值 | `sources/zizzs.com.txt` |

> 原卷 PDF 为 6 页图片版，本环境无中文 OCR 语言包，未做逐字 OCR；其题号与结构通过搜索引擎索引文本及两个微信版本交叉核对。微信页面反爬，正文通过 WebSearch 取得原文摘录后落盘。逐次访问记录见 `sources/SOURCES.md`。

## 比对结论

- **双域名题干核验**：蓝印花布（1～2）、H山沙尘暴（3～4）、古村（5～7）、M集团（11～13）、北美锋面（14～16）的题干与选项在 renrendoc.com 与 gaokaozhitongche.com 逐字一致，与微信整理版及原卷 PDF 索引文本一致。
- **题号冲突（降级 partial 的主因）**：两个网页文字版把 M 集团错排为 8～10、北美锋面为 11～13、综合题为 14～16；原卷 PDF 与含官方答案的微信版按原卷编号为 11～13、14～16、17～19。本库采用后者。
- **答案**：`1 C、2 B、3 A、4 C、5 D、6 D、7 A、8～10 缺、11 B、12 D、13 C、14 A、15 B、16 A`。文字版的“8 B、9 D、10 C、11 A、12 B、13 A”与官方答案版内容相同，仅题号整体前移 3 位。
- **缺口**：第 8～10 题（南美洲W山脉题组）在所有来源中均无题干、选项与答案。微信版明确注明“网络上未能找到江西卷8-10题的资源”；评析仅描述题组主题，不足以还原原题，故留空，不编造，不声明 `meta.total_score`。
- **分值**：原卷选择题 16×3=48 分，综合题 17 题 17 分、18 题 16 分、19 题 19 分，合计 52 分。小问分值见 zizzs.com 回忆版与微信官方答案解析版。
- **评分细则**：未取得官方评分细则原文；微信版仅列各大题与部分小问分值，未逐得分点列明，按规范不作为细则。17～19 题所有小问均为 `rubric_status: not_found`、`rubric: null`。
- **状态**：`verification.status: partial`——题号冲突且第 8～10 题缺失。

## 图片

H山地形与土壤剖面图、古村聚落图、M集团布局表、北美锋面图、地质剖面图、木斯塘地形图、柑橘园径流过程图均未在来源中取得可归档的独立图片文件，按规程不写 `figures`。

## 版权说明

以上材料均来自公开可访问的网络页面，仅供高考真题整理与教学研究使用，著作权归原权利人所有。若权利人提出异议，本项目将按要求删除相关内容。

## 评分细则检索记录

- 访问日期：2026-11-30
- 检索来源：`mp.weixin.qq.com`（《2025年高考地理江西卷及官方答案》）、`zizzs.com`、`gaokaozhitongche.com`、`renrendoc.com`、`21cnjy.com`。
- 逐点核对结论：公众号原文明确注明“江西卷综合题各大题和每小问的分值均未确定”，仅给出简洁版答案与解析；`zizzs.com` 所列 7分/4分/6分等为小问总分，非逐点给分。各来源均无带逐点分值的评分细则原文。
- 结论：8 个综合题小问维持 `not_found`。
