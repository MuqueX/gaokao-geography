# 2024 甘肃卷（地理）采集记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| renrendoc.com | https://renrendoc.com/paper/368441147.html | 2026-11-29 | 原卷题干、选项、材料、参考答案（网页文字版） |
| gaokzx.com | https://cdn.gaokzx.com/17192992572342024%E7%94%98%E8%82%83%E9%AB%98%E8%80%83%E5%9C%B0%E7%90%86%E8%AF%95%E9%A2%98%E5%8F%8A%E7%AD%94%E6%A1%88.pdf | 2026-11-29 | 答案键、综合题各小问分值（PDF） |
| 21cnjy.com | https://zy.21cnjy.com/20679778 | 2026-11-29 | 第二域名，核对第1～3题题干/题号/选项 |

## 验证结论

- 双域名（renrendoc.com 与 gaokzx.com、21cnjy.com）题干、题号、选项、分值逐题一致，判定试卷真实，`verification.status: verified`。
- 答案键：1.C 2.B 3.D 4.D 5.B 6.B 7.C 8.B 9.A 10.D 11.B 12.C 13.A 14.C 15.B 16.B；gaokzx 答案页与 renrendoc 解析版完全一致。
- 题型结构：选择题16题×3分=48分；非选择题17～19题共52分（17题16分、18题18分、19题18分），满分100分。
- 评分细则：检索上述来源及学科网等，未找到含得分点与分值的官方评分细则原文，综合题各小问均标 `not_found` + `rubric: null`。

## 文件说明

- `sources/source-gaokzx.pdf`：原始 PDF（3.6MB，试题为图片版、答案为文字版）。
- `sources/source-gaokzx.txt`：pdftotext -layout 提取的答案页文字。
- `sources/renrendoc.com.txt`、`sources/21cnjy.com.txt`：网页文本（首行 URL）。
- `pages/page-1.png` ～ `page-9.png`：pdftoppm 生成页面图。

## 版权声明

原始试题与答案版权归原命题机构及发布网站所有，本仓库仅作个人学习、研究与备考用途收录，不作为商业用途。如权利人认为不当，请与仓库维护者联系处理。
