# 2023 年全国乙卷 · 文科综合（地理部分）

- 结构化数据：[data/2023/全国乙卷.yaml](../../../data/2023/全国乙卷.yaml)
- 来源归档：[sources/SOURCES.md](sources/SOURCES.md)
- 验证日期：2026-11-30
- 结论：双域名题干逐题一致；选择题答案五源一致；官方评分细则未找到

## 试卷结构

- 选择题 1—11 题，每题 4 分，共 44 分
- 必考题 36 题（22 分）、37 题（24 分），共 46 分
- 选考题 43（旅游地理）、44（环境保护）二选一，每题 10 分
- 满分 100 分；适用省份据网络资料为河南、江西、陕西、甘肃、内蒙古、青海、宁夏、新疆（以当年考试院公告为准）

## 文件清单

| 文件 | 来源 | 说明 |
| --- | --- | --- |
| `sources/weixin.qq.com.txt` | mp.weixin.qq.com | 网页全文（题干、答案、解析），首行含 URL 与访问日期 |
| `sources/mayiwenku.com.txt` | www.mayiwenku.com | DOCX 网页预览文字版（题干、答案、解析） |
| `sources/dochui.com.txt` | m.dochui.com | 解析版网页预览文字版 |
| `sources/5068.com.txt` | m.5068.com | 选择题答案页 |
| `sources/nxeduyun.com-1.pdf` | player.nxeduyun.com | 《2023年普通高考全国乙卷地理试题研究报告》，11 页 |
| `sources/nxeduyun.com-1.txt` | player.nxeduyun.com | 上述 PDF 的 pdftotext 提取版 |
| `sources/renrendoc.com.txt` | m.renrendoc.com | 标称"解析+评分细则"页面，用于细则核验（内容错配，未采用） |

> 原卷插图（图 1、图 5、图 6、表 1）未取得真实图像文件，故 YAML 未写 `figures`，相关材料注明"原图见来源链接"。

## 来源

| 域名 | 标题 | URL |
| --- | --- | --- |
| weixin.qq.com | 2023·全国乙卷高考地理真题及参考答案 | http://mp.weixin.qq.com/s?__biz=Mzk0NzQxMDc1OQ==&mid=2247483773&idx=1&sn=4959df4870413a391196629fec6898c1&chksm=c20e39f72f7637a36f6bbd38cd29fa2c07b63c6f8d5e0658fdb63a9f1cf8c88a7704b4977dd2 |
| mayiwenku.com | 2023年高考真题——文综地理（全国乙卷）含解析 | https://www.mayiwenku.com/p-57901257.html |
| dochui.com | 精品解析：2023年高考全国乙卷地理真题（解析版） | http://m.dochui.com/edu/gaokao/21/21389.html |
| 5068.com | 2023年高考真题全国乙卷文综地理高考真题（含答案） | https://m.5068.com/gaokao/a749173.html |
| nxeduyun.com | 《2023年普通高考全国乙卷地理试题研究报告》 | https://player.nxeduyun.com/cloud38/2023/6/22/9/1/admin/0141ca61dc0784fc7fda059430d8d0d8.pdf |
| renrendoc.com | 【试卷】2023年全国乙卷地理（解析+评分细则） | https://m.renrendoc.com/paper/273862841.html |

## 比对结论

- 题号：五个真题来源均用原卷题号 1—11、36、37、43、44，无 12—15 重排。
- 题干、选项、分值：weixin.qq.com 全文、mayiwenku.com 文字版、nxeduyun.com PDF 试题报告、dochui.com 解析版逐题一致；重点核对第 1、4、9、36、37 题。
- 答案：weixin.qq.com、mayiwenku.com、dochui.com、5068.com、nxeduyun.com 五源一致（1B 2D 3B 4C 5B 6A 7A 8C 9D 10B 11C）。
- dochui.com 页面文本丢失①②③④序号，其选项未被采用。
- 第 43 题答案错配：weixin.qq.com 全文所附第 43 题答案为 2022 年全国乙卷"评价观景台"的答案，与本卷"景区数字化"设问不符，已弃用；本库改用 nxeduyun.com 试题研究报告中与本卷匹配的原文。
- 评分细则：已执行"评分细则 / 阅卷给分点 / 评分标准 36、37 题"三组检索。renrendoc.com 与 jinchutou.com 标称"解析+评分细则"，但其所附细则为"海平面上升（1分）陆面上升（1分）甲站纬度高……"，经核对系 2022 年全国乙卷第 37 题（海岸线变化）内容，与本卷 36（库里蒂巴公交）、37（夏威夷岛二氧化碳）不符，判定文档拼接错配，不予采用；其余来源仅有参考答案与解析。故 36、37、43、44 各小问均标 `rubric_status: not_found`、`rubric: null`。
- 适用省份清单：部分来源列 6 省区、部分列 8 省区，差异已在 YAML 中说明。

## 版权

本目录文件仅用于教学研究与版本比对。试题、答案著作权归原命题机构及出版单位所有；如有侵权，请发起 Issue，核实后立即删除。
