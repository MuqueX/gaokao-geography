# 2025 年安徽卷 · 普通高中学业水平选择性考试（地理）

- 结构化数据：[data/2025/安徽卷.yaml](../../../data/2025/安徽卷.yaml)
- 验证日期：2026-11-29
- 结论：双源题干逐题一致，试卷真实；答案双源一致；官方评分细则未找到

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/gaokaozhitongche.com.txt` | app.gaokaozhitongche.com | 网页正文，含题干、分值与答案 |
| `sources/gaokaozhitongche.com-1.pdf` | img.gaokaozhitongche.com | 试卷 PDF，16 页（试题 7 页 + 答案） |
| `sources/renrendoc.com.txt` | www.renrendoc.com | 解析卷网页文字版，含答案与解析 |
| `pages/page-01.png` ~ `page-16.png` | 由上述 PDF 渲染 | 供 YAML 中 figures 引用 |

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gaokaozhitongche.com | 2025安徽高考（新高考Ⅰ卷）地理真题及参考答案 | https://app.gaokaozhitongche.com/newsexam/pc/aD30G68M |
| renrendoc.com | 安徽卷2025年高考地理真题含解析 | https://www.renrendoc.com/paper/459162699.html |
| doc88.com | 2025年安徽高考地理真题(解析版) | https://www.doc88.com/p-64268422853989.html |

## 比对结论

- 题干、题号、选项、分值：高考直通车网页/PDF 与人人文库解析版逐题一致（广交会、智慧农场、老城南、勐波罗河、树篱、野火等 6 组选择题材料；17 湘潭市、18 如东光伏、19 冷涌）。
- 答案：1 B、2 D、3 A、4 C、5 A、6 B、7 D、8 D、9 B、10 B、11 C、12 C、13 A、14 C、15 D、16 D；两主源完全一致。
- **排除误标来源**：book118.com 题为“2025年普通高中学业水平选择性考试 地理(安徽)”的文档正文以“伏羲一号”风渔融合开篇，与本卷完全不同，页眉标“白卷·地理试题(安徽)”，判定为模拟/白卷误标，未采用。
- 评分细则：参考答案仅有总体“评分说明”与各小问参考答案，无逐点分值的官方细则；17—19 题各小问均标 `not_found`。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。

## 评分细则检索记录

- 2026-11-30：微信公众号「半个春秋」《2025年高考地理真题（安徽卷）》（`sources/mp.weixin.qq.com-anhui-fenxi.txt`，http://mp.weixin.qq.com/s?__biz=MzAwNTAxODU5MQ==&mid=2247502612&idx=1&sn=65280694f7919fdb211fbb55b5bd9c38，2025-11-03）"官方答案及评分细则"部分含逐点给分。据此将 17(2)、17(3)、18(2)、19(3) 共 4 小问升级为 `found`，`rubric_source` 标注"二手"。
- 17(1)、18(1)、18(3)、19(1)、19(2) 原文仅见参考答案或未逐点给分，按门槛维持 `not_found`。
- 原 README 中"评分细则未找到"的表述已被本次补检索更新；来源为二手整理版，非省考试院官方原件。
