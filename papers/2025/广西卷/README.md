# 2025 年广西卷 · 普通高中学业水平选择性考试（地理）

- 结构化数据：[data/2025/广西卷.yaml](../../../data/2025/广西卷.yaml)
- 验证日期：2026-11-29
- 结论：多源题干、题号、选项逐题一致；答案采用两源一致版本；官方评分细则未找到

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/source-gaokaozhitongche.pdf` | img.gaokaozhitongche.com | 原卷 PDF，7页，图片版（无文本层） |
| `sources/source-gaokaozhitongche.txt` | 同上 | pdftotext 提取结果（图片版无文本，仅分页符） |
| `sources/gaokaozhitongche.com.txt` | app.gaokaozhitongche.com | 网页文字：完整题干、选项、答案 |
| `sources/mp.weixin.qq.com.txt` | mp.weixin.qq.com | 公众号试题与官方答案全文 |
| `pages/page-1.png` ~ `page-7.png` | img.gaokaozhitongche.com PDF | 原卷页面图（pdftoppm 120dpi） |

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| gaokaozhitongche.com | 2025广西高考（新高考Ⅱ卷）地理真题及参考答案 | https://app.gaokaozhitongche.com/newsexam/pc/bD1bJpNM |
| gaokaozhitongche.com | 2025年广西高考地理真题（PDF） | https://img.gaokaozhitongche.com/resource/pdf/paper/202511/20251103013324_NeLF98.pdf |
| mp.weixin.qq.com | 2025年高考（广西卷）地理真题及官方答案 | http://mp.weixin.qq.com/s?__biz=MzkwNzg2NzQ5Mg==&mid=2247485314&idx=1&sn=5b633ec7ce0472b5c29ba02f7727acb7&chksm=c1e78b8b2531281f1e9b122fd6c41881b152471fc00c1f9da7f59f4785ec3b3b76557b256a20#rd |
| 21cnjy.com | 【精品解析】【高考真题】2025年广西地理真题试卷 | https://zy.21cnjy.com/24970977 |
| 21cnjy.com | (网络参考版)广西2025年高考真题地理试卷（含答案） | https://zy.21cnjy.com/24115770 |

## 比对结论

- 题干、题号、选项：第1～16题及第17～19题设问在 gaokaozhitongche.com、mp.weixin.qq.com、21cnjy.com 三域逐题一致。
- 答案：采用高考直通车与公众号「官方答案」一致的 1B 2A 3C 4C 5B 6D 7B 8A 9C 10B 11A 12D 13A 14B 15C 16D；二一教育「网络参考版」有5处不同，未采用。
- 分值：选择题48分，非选择题合计52分；来源未逐题给出17～19题分值，YAML 未填写该题组 score。
- 评分细则：仅见参考答案要点，未找到逐点给分细则，各小问均标 `not_found`。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。

## 评分细则检索记录（2026-11-30 补检索）

在微信公众号「2025 高考地理广西卷答案网络版」推文内检出《2025 年广西普通高中学业水平选择性考试 地理科参考答案》，
逐小问带分值（如 17(1)「(2分)」×3、18(1)「答对3点得6分」、18(2)「地价(地租)、(1分)交通条件。(1分)」、19(2)「风力沉积…(1分)…(2分)」），
设问与本卷逐题一致；另有两个公众号推文及高考直通车 PDF 检出同样逐点分值，可互证。
据此 17～19 题共 10 个小问全部升级为 `rubric_status: found`，`rubric` 照录原文，`rubric_source` 标注「二手：微信公众号…」。
该答案为网络整理/二手来源，不是考试院官方评分细则原件。证据见 `sources/mp.weixin.qq.com-评分参考.txt`。
高考直通车网页与二一教育仅有答案要点、无逐点分值，未采信。
