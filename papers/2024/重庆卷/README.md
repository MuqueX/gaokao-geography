# 2024 年重庆卷地理：来源与核验记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| gaokzx.com | https://cdn.gaokzx.com/17271482763042024%E9%87%8D%E5%BA%86%E9%AB%98%E8%80%83%E5%9C%B0%E7%90%86%E8%AF%95%E9%A2%98%E5%8F%8A%E7%AD%94%E6%A1%88.pdf | 2026-11-29 | 原卷 PDF（11 页）：题干、图、参考答案与解析 |
| xuexitifen.com | https://xuexitifen.com/doc/1598.html | 2026-11-29 | 学科网解析卷：题干、选项、答案、解析独立复核 |
| bodocs.net | https://www.bodocs.net/doc/6522717796.html | 2026-11-29 | 选择题答案串与综合题答案复核 |
| 21cnjy.com | https://zy.21cnjy.com/23240235 | 2026-11-29 | 综合题 18 答案与解析复核 |

原始 PDF：`sources/source-cdn.gaokzx.com.pdf`；提取文本：`sources/source-cdn.gaokzx.com.txt`（首行记录 URL 与访问日期）；
页面图：`pages/page-01.png` ～ `page-11.png`。
xuexitifen.com、bodocs.net、21cnjy.com 三站的 curl 请求被反爬（403/502）拦截，原文未能落盘；
其内容通过 WebFetch/WebSearch 实际访问后逐题比对，核对记录见本文件与 YAML 的 `verification`。

## 核验结论

- 试卷结构：选择题 15×3=45 分；综合题 16～18 共 55 分；合计 100 分，考试时间 75 分钟。
- 答案：1 A、2 C、3 C、4 A、5 B、6 A、7 C、8 D、9 B、10 B、11 D、12 C、13 D、14 A、15 B。
  gaokzx 原卷 PDF、xuexitifen（学科网解析卷）、bodocs、21cnjy 四源逐题一致，无实质性差异。
- 综合题 16～18 各小问答案在 gaokzx PDF 与 bodocs、21cnjy 中一致；原卷未标注小问分值，故未填写 `score`。
- 未找到含得分点与分值的官方评分细则，综合题各小问均标 `rubric_status: not_found`。
- 原卷 PDF 为文字版，已用 pdftotext 提取全文、pdftoppm 生成 11 张页面图；6 幅图在 YAML 中通过 `figures` 引用对应页面。

## 版权声明

本题库为高考地理真题的整理与学习用途归档，题目与解析版权归原作者及原发布方所有。
原卷 PDF 来自公开可访问的 gaokzx.com，仅用于本题库核验与学习用途；如有版权异议，请联系仓库维护者删除。
