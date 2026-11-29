# 2025 甘肃卷（地理）采集记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| gaokaozhitongche.com | https://app.gaokaozhitongche.com/newsexam/pc/RMedKp3D | 2026-11-29 | 原卷题干、选项、材料与参考答案（PDF+网页） |
| qq.com | http://mp.weixin.qq.com/s?__biz=MzYyMzQ3NTY1OA==&mid=2247486148&idx=1&sn=b7189429e59d8d26c4a64a7754606502 | 2026-11-29 | 第二域名，逐题解析版核对题干与答案 |
| renrendoc.com | https://renrendoc.com/paper/461671846.html | 2026-11-29 | 第三来源，核对第1～3题 |

## 验证结论

- 双域名（gaokaozhitongche.com 与 qq.com）题干、题号、选项逐题一致，判定试卷真实，`verification.status: verified`。
- 答案键：1.C 2.D 3.D 4.B 5.B 6.A 7.B 8.B 9.B 10.C 11.C 12.D 13.C 14.A 15.A 16.C，三来源一致。
- 题型结构：选择题16题×3分=48分；非选择题17～19题共52分（各小问分值未在来源中载明，YAML 中留空），满分100分。
- 发现一处来源差异：某解析文将第18题山火年份误作“2015年/500年来”，本库按两来源一致的“2025年2月26日/50年来”收录，已写入 verification.discrepancies。
- 评分细则：未找到含得分点与分值的官方原文，综合题各小问均标 `not_found` + `rubric: null`。

## 文件说明

- `sources/source-gaokaozhitongche.pdf`：原始 PDF（8页，图片版）。
- `sources/gaokaozhitongche.com.txt`、`qq.com.txt`、`renrendoc.com.txt`：网页文本（首行 URL）。
- `pages/page-1.png` ～ `page-8.png`：pdftoppm 生成页面图。

## 版权声明

原始试题与答案版权归原命题机构及发布网站所有，本仓库仅作个人学习、研究与备考用途收录，不作为商业用途。如权利人认为不当，请与仓库维护者联系处理。
