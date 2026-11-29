# 2026 甘肃卷（地理）采集记录

## 来源表

| 域名 | URL | 访问日期 | 用途 |
| --- | --- | --- | --- |
| qq.com | http://mp.weixin.qq.com/s?__biz=MzkxODM4Nzc5NA==&mid=2247487276&idx=1&sn=be9d69e13e05fb11b86c9a0be2fbf63c | 2026-11-29 | 原卷6页全文+官方答案2页（primary） |
| 21cnjy.com | https://zy.21cnjy.com/26552075 | 2026-11-29 | 答案键、综合题参考答案、逐题解析 |
| zujuan.com | https://mtiku.zujuan.com/map/paper-8014227.shtml | 2026-11-29 | 第二/三域名，逐题核对16道选择题题干与选项 |

## 验证结论

- 双域名（qq.com 与 21cnjy.com、zujuan.com）题干、题号、选项逐题一致，判定试卷真实，`verification.status: verified`。
- 答案键：1.C 2.B 3.A 4.A 5.D 6.B 7.A 8.D 9.C 10.A 11.D 12.C 13.B 14.C 15.D 16.C。
- 来源差异：公众号“官方答案”表第1～3题排为 A、C、B，与其自身解析及 21cnjy 两版不符，判为表格错位；某深度解析文第9题 D、第12题 A 与答案键 C、C 不符。均已写入 verification.discrepancies，本库采用多数来源一致的答案。
- 题型结构：选择题16题×3分=48分；非选择题17题18分（6+6+6）、18题16分（4+6+6）、19题18分（6+6+6），共52分，满分100分。
- 评分细则：未找到含得分点与分值的官方评分细则原文，综合题各小问均标 `not_found` + `rubric: null`。

## 文件说明

- `sources/qq.com.txt`、`sources/21cnjy.com.txt`、`sources/zujuan.com.txt`：网页文本（首行 URL）。
- `pages/`：已创建页面图目录（本卷原卷来自网页，未嵌入 PDF，YAML 中未引用 figures）。

## 版权声明

原始试题与答案版权归原命题机构及发布网站所有，本仓库仅作个人学习、研究与备考用途收录，不作为商业用途。如权利人认为不当，请与仓库维护者联系处理。
