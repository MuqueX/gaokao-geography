# 2013 年四川文综卷文综地理 — 来源与验证记录

## 来源表

| 域名 | URL | 访问日期 | 格式 | 用途 |
|---|---|---|---|---|
| zy.21cnjy.com | https://zy.21cnjy.com/1273785 | 2026-11-30 | 网页文字版 | 题干、题号、选项、答案、解析（主源） |
| mp.weixin.qq.com | http://mp.weixin.qq.com/s?__biz=MzI1MzkxMzc0OA==&mid=2247537058&idx=6&sn=13cdf4adbed35d16d754aa801db57bb7 | 2026-11-30 | 网页文字版 | 题干复核、答案、13/14 题逐点分值 |
| file.xdf.cn | https://file.xdf.cn/uploads/130610/124_130610172253pOtoF4mRgNDn7zOk.pdf | 2026-11-30 | PDF 文字版（6 页） | 第 1～7 题答案复核 |

## 本地文件

- `sources/21cnjy.com.txt` — 二一教育网页文本（首行 URL）
- `sources/mp.weixin.qq.com.txt` — 微信公众号高清解析版网页文本（首行 URL）
- `sources/source-xdf.pdf`、`sources/source-xdf.txt` — 新东方解析 PDF 及 pdftotext -layout 提取文本
- `pages/page-1.png` ～ `page-6.png` — 由 `pdftoppm -png -r 120` 生成

## 验证结论

- 双域名验证：21cnjy.com 与 qq.com（微信）逐题比对 12 道选择题及 13、14 题题干，题号、题干、选项一致；答案一致。
- 新东方 PDF 复核第 1～7 题答案一致。
- 差异：第 3 题微信版选项 B 排版误作「东北风」，以 21cnjy 原卷版为准；第 6 题 C 项「酿酒/酿造」用字差异。详见 YAML `verification.discrepancies`。
- `verification.status: verified`。
- 评分细则：未找到四川省考试院官方细则；13、14 题逐点分值来自微信解析版（二手），标 `rubric_status: found`、`rubric_source` 注明二手。

## 版权声明

本目录所存原始网页文本与 PDF 仅用于真题库溯源、核对与学术研究，版权归原作者及原发布站点所有。本库不据此营利，亦不替代原卷使用。
