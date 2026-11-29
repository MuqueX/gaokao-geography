# 2023 年辽宁卷 · 地理

- 结构化数据：[data/2023/辽宁卷.yaml](../../../data/2023/辽宁卷.yaml)
- 归档日期：2026-11-29
- 结论：四源题干逐题一致（试卷真实）；答案与评分参考取自转录的官方《参考答案和评分参考》；9 个小问均找到逐点分值，标 `found`（二手转录件）

## 试卷结构

- 一、选择题 I：16 小题 × 3 分 = 48 分
- 二、非选择题：17（16 分）+ 18（18 分）+ 19（18 分）= 52 分
- 满分 100 分；`meta.exam_type: 新高考`，`meta.region: 辽宁`

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/pptku.net.txt` | www.pptku.net | 原卷 docx 网页预览转录，含"地理参考答案和评分参考"（逐点分值） |
| `sources/mp.weixin.qq.com.txt` | mp.weixin.qq.com | 微信公众号"地理考试与生活"全文，含答案与逐题解析 |
| `sources/kimooc.com.txt` | kimooc.com | 金课件全文，含答案解析 |
| `sources/985ks.com.txt` | m.985ks.com | 985 考试网全文，含参考答案 |
| `sources/SOURCES.md` | — | fetch_source.py 生成的来源归档记录 |

> 原卷含多幅地图与统计图，本次未取得可归档的真实图片，未建 `pages/`，YAML 中未写 `figures` 字段，题干/材料注明"原图见来源链接"。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| pptku.net | 2023年辽宁省普通高中学业水平选择性考试地理试题 | https://www.pptku.net/doc/2b20809203.html |
| mp.weixin.qq.com | 2023年辽宁省普通高中学业水平选择性考试 地理（地理考试与生活） | http://mp.weixin.qq.com/s?__biz=MzA3MjU1ODE5OA==&mid=2657003710&idx=8&sn=fdbf34692ed687a95d020e97ac7f1a80&chksm=8527a7a8e1cc8eb907ac9027f81800bd38becf96154b990ce8bddfde8ad531d46b4bed549186#rd |
| kimooc.com | 2023年高考真题 地理 (辽宁卷) | https://kimooc.com/moni-show-8621.html |
| 985ks.com | 2023年辽宁普通高中学业水平选择性考试地理试题及答案 | http://m.985ks.com/show/152844.html |

## 比对结论

- 题干、题号、选项、分值：pptku.net、mp.weixin.qq.com、kimooc.com、985ks.com 四源逐题一致（1～16 题四选项、17～19 题材料设问与分值全同）。
- 选择题答案：1 D、2 A、3 B、4 B、5 B、6 B、7 D、8 B、9 D、10 C、11 A、12 B、13 B、14 D、15 D、16 A，与官方评分参考一致。
- 错误版本：微信"常在巅峰"（3 D、5 C、15 A）、新浪转载（3 D、5 C、9 A、13 C）、ima.qq.com（15 A）等解析版与官方冲突，未采用。
- 分值冲突：第 17 题网络版标 (1)4 分/(2)6 分/(3)6 分；官方评分参考为 (1)6 分/(2)4 分/(3)6 分，本库采官方值。
- 第 18(3) 转录原文写"降水较乙地少/较乙地多"，设问主语为乙地，网络版写"较甲地少/多"；`rubric` 保留转录原文，`answer_note` 说明差异。
- 评分细则：找到 pptku.net 转录的官方《参考答案和评分参考》，逐点标注分值，17～19 题 9 个小问均标 `found`；系二手转录件，非省招考办原件 PDF。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
