# 2022 年辽宁卷 · 地理

- 结构化数据：[data/2022/辽宁卷.yaml](../../../data/2022/辽宁卷.yaml)
- 验证日期：2026-11-29
- 结论：双域名（及以上）题干逐题一致，试卷真实；答案采用官方参考答案 PDF 并与多源比对；官方评分细则未找到

## 试卷结构

2022 年辽宁省普通高中学业水平等级性考试（新高考选择性考试）地理，满分 100 分，考试时间 75 分钟。
选择题 16 小题 × 3 分 = 48 分；非选择题 17、18、19 题共 52 分（16 + 18 + 18）。

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/gaokao.eol.cn-1.pdf` | gaokao.eol.cn | 中国教育在线原卷 PDF，5 页，文字可提取 |
| `sources/zizzs.com-1.pdf` | cdn.zizzs.com | 署名“辽宁省2022年普通高等学校招生选择性考试 地理参考答案”的 PDF，2 页（扫描版） |
| `sources/cooco.net.cn.txt` | gzdl.cooco.net.cn | 真题含解析网页文本，含第 1～17、19 题及答案解析 |
| `sources/cgzdl.com.txt` | m.cgzdl.com | 试题分析 1～7 页文本，含各小问分值、表2 数据与解析 |
| `sources/SOURCES.md` | — | 归档记录 |

> 原卷配图（图1—图9、表1、表2）未取得可用图片文件，故未建立 `pages/`，YAML 中也不写 `figures`，
> 仅在题目 note 中注明“原图见来源链接”。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gaokao.eol.cn | 辽宁省2022年普通高中学业水平等级性考试地理（原卷PDF） | https://gaokao.eol.cn/shiti/zhenti/202208/W020220802522903920938.pdf |
| cgzdl.com | 2022年高考辽宁卷地理试题分析（共7页） | http://m.cgzdl.com/jiaoxue/gaokao/21143_7.html |
| cooco.net.cn | 2022年新高考辽宁卷地理真题含解析 | http://gzdl.cooco.net.cn/paper/1687224977 |
| zizzs.com | 辽宁省2022年普通高等学校招生选择性考试 地理参考答案 | https://cdn.zizzs.com/zixunzhan/202310/c922ff61-8375-450e-a91d-ae228591c818.pdf |
| 21cnjy.com | 【高考真题】2022年高考辽宁地理高考真题（word版，含答案） | https://zy.21cnjy.com/12781403 |

## 比对结论

- **题干**：gaokao.eol.cn 原卷 PDF 与 cgzdl.com、cooco.net.cn 的第 1～16 题题干、四选项顺序及第 17～19 题材料、小问全部一致，逐题核对超过 3 道。
- **答案**：1.D 2.B 3.C 4.B 5.C 6.D 7.D 8.C 9.B 10.B 11.C 12.D 13.B 14.D 15.A 16.A，与 zizzs.com 参考答案 PDF、21cnjy.com、cooco.net.cn 一致。
- **冲突**：第 9 题 cgzdl.com 标 C（其解析持异见），官方参考答案等四源均为 B，本库采用 B；第 6 题 kimooc.com 标 C，与官方 A 不符，未采用；cgzdl.com 第 16 题答案漏印、第 18/19 题答案为空，均按官方参考答案补入，未由解析反推。
- **评分细则**：三组关键词检索（评分细则 / 阅卷给分点 / 评分标准 题号）均只找到参考答案与解析，未见含逐点分值的官方细则，9 个小问全部 `not_found` + `rubric: null`。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
