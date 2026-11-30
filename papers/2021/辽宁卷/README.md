# 2021 年辽宁卷 · 地理

- 结构化数据：[data/2021/辽宁卷.yaml](../../../data/2021/辽宁卷.yaml)
- 验证日期：2026-11-29
- 结论：原卷 PDF + 两个独立题库网站逐题一致，试卷真实；16 道选择题答案四来源一致；评分细则未找到
- 试卷性质：2021 年辽宁省普通高中学业水平选择性考试地理（辽宁 2021 年首次新高考，地理单科，满分 100 分）

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/gengsan.com-1.pdf` | www.gengsan.com | 原卷 PDF，6 页，含原图与参考答案（主来源） |
| `sources/gengsan.com.txt` | www.gengsan.com | 上述 PDF 的 `pdftotext` 文本提取 |
| `sources/kimooc.com.txt` | kimooc.com | 金课件题库网页正文（题干、选项、分值、答案、解析，独立第二来源） |
| `sources/gzdl.cooco.net.cn.txt` | gzdl.cooco.net.cn | 可圈可点高中地理网网页正文（题干、答案、解析，独立第三来源） |
| `sources/gaokao.eol.cn-1.docx` / `-1.bin` / `.txt` | gaokao.eol.cn | 中国教育在线真题页面与文档版，用于答案键复核；疑与原卷 PDF 为同一文档转载 |
| `sources/SOURCES.md` | — | 来源归档记录 |
| `pages/page-1.png` ~ `page-6.png` | gengsan.com PDF | 原卷页面图，供 YAML 中 `figures` 引用 |

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gengsan.com | 2021年辽宁省普通高等学校招生选择性考试地理（含参考答案） | https://www.gengsan.com/ziyuan/wenjian/tupian/2022/05/1652775289177995.pdf |
| kimooc.com | 2021年高考真题 地理（辽宁卷） | https://kimooc.com/moni-show-7490.html |
| gzdl.cooco.net.cn | 2021年高考辽宁卷地理真题含答案解析 | http://gzdl.cooco.net.cn/paper/1634097081 |
| gaokao.eol.cn | 辽宁2021年高考地理真题 / 2021年新高考辽宁地理高考真题文档版 | https://gaokao.eol.cn/shiti/dl/202111/t20211116_2175779.shtml |

## 比对结论

- 卷面结构：选择题 16 小题 × 3 分 = 48 分；非选择题 17（6+6+6=18 分）、18（8+8=16 分）、
  19（6+6+6=18 分）共 52 分，全卷 100 分。
- 题干、题号、选项、分值：逐题核对第 1、2、4、6、7、8、11、12、13、14、15、16 题及三个综合题的
  材料与小问分值，gengsan.com PDF、kimooc.com、gzdl.cooco.net.cn 三处一致。
- 选择题答案：1 D、2 C、3 A、4 B、5 D、6 B、7 B、8 A、9 C、10 B、11 D、12 A、13 C、14 A、
  15 C、16 D；原卷 PDF 答案页、中国教育在线文档版、金课件、可圈可点四来源一致。
- 分歧：一篇微信公众号解析版给出第 7 题 A、第 12 题 D，与原卷 PDF 答案页及三来源冲突；本库采用
  原卷 PDF 答案页与多来源一致版本（7 B、12 A），差异记入 YAML `verification.discrepancies`。
- 评分细则：三组关键词检索后，仅找到“21 年辽宁卷 19 题（官方解析）”的[命题意图][试题解析]、
  《2021 年辽宁省普通高等学校招生选择性考试地理试题分析》（载《辽宁招生考试》，含试题评价与难度系数）
  以及各类解析版答案，均不含逐点分值；17、18、19 题共 8 个小问全部标 `not_found` + `rubric: null`。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。

## 评分细则检索记录

- 访问日期：2026-11-30
- 检索来源：`gengsan.com`、`gaokao.eol.cn`、`kimooc.com`、`gzdl.cooco.net.cn`、`huixiang.com`、`wenku.baidu.com`、`mp.weixin.qq.com`（《21年辽宁卷19题(官方解析)》）。
- 逐点核对结论：`gengsan.com`、`wenku.baidu.com` 仅给参考答案文字；`kimooc.com`、`huixiang.com` 及“官方解析”文章含 [命题意图][试题解析]，仅在题干标 17～19 题各小问分值（如 19(1) 6分），无逐点给分点与每点分值。属“参考答案/解析+每题分值”，按 DATA_SPEC 不构成评分细则，且禁止由解析反推。
- 结论：8 个综合题小问维持 `not_found`。
