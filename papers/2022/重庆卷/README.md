# 2022 年重庆卷地理：来源与核验记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| mp.weixin.qq.com | https://mp.weixin.qq.com/s?__biz=MzI5OTI0NDg2Mw==&mid=2247485914&idx=1&sn=b5b9ce1d8e9d45b2101c87657773b9d7 | 2026-11-29 | 原卷 OCR、答案表、题干、选项顺序、综合题参考答案与解析 |
| kimooc.com | https://kimooc.com/moni-show-8349.html | 2026-11-29 | 选择题 1～15 题干与答案内容独立复核 |
| yeyulingfeng.com | https://www.yeyulingfeng.com/wendang/75773.html | 2026-11-29 | 第 7～10 题与综合题 16～18 复核 |
| renrendoc.com | https://www.renrendoc.com/paper/338702653.html | 2026-11-29 | 综合题 16～18 复核（与 yeyulingfeng 同源） |
| 21cnjy.com | https://zy.21cnjy.com/16350297 | 2026-11-29 | 综合题答案复核 |

原始网页文本见 `sources/*.txt`（首行记录 URL 与访问日期），原始 HTML 见 `sources/*_raw.html`。

## 核验结论

- 试卷结构：选择题 15×3=45 分；必考题 16（15 分）+17（16 分）+18（16 分）=47 分；选考题 19/20 二选一，8 分；合计 100 分。
- 选择题答案（原卷选项顺序）：1 C、2 A、3 B、4 A、5 D、6 D、7 D、8 A、9 B、10 D、11 B、12 B、13 C、14 B、15 C。
  与 kimooc 的选项内容逐题对照一致（kimooc 选项排列顺序不同，正确选项内容相同）。
- 第 16(2) 题采用原卷表述“甲乙两地受相同季风影响，甲地年降水量更大”，答案按多数来源为西南季风（到达早、退出晚及地形抬升）；
  kimooc 的“1～2 月东北季风经孟加拉湾”版本未采用，已在 YAML 中记录差异。
- 未找到含得分点与分值的官方评分细则，综合题各小问均标 `rubric_status: not_found`。
- 未找到可直接下载的原卷 PDF，故无 `pages/` 页面图，图中信息以文字描述保留，`completeness: partial`。

## 版权声明

本题库为高考地理真题的整理与学习用途归档，题目与解析版权归原作者及原发布方所有。
上述来源均为公开可访问网页，仅保留核验所必需的文本片段；如有版权异议，请联系仓库维护者删除。
