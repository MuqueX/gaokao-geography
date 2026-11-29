# 2023 年山东卷 · 证据与说明

## 1. 试卷信息

| 项目 | 内容 |
| --- | --- |
| 卷头 | 2023 年全省普通高中学业水平等级考试 地理 |
| 结构 | 选择题 15×3＝45；非选择题 16（12）17（14）18（13）19（16）共 55 分 |
| 数据文件 | [data/2023/山东卷.yaml](../../../data/2023/山东卷.yaml) |
| 验证结论 | 多域题干、分值一致；答案键存在多版本冲突，逐题记录并将冲突题标 verified:false；无评分细则 |

## 2. 来源

| 域名 | 标题 | 形式 | 归档文件 | 用途 |
| --- | --- | --- | --- | --- |
| gaokao.cn | 2023年全省普通高中学业水平等级考试 地理（参考答案） | PDF 文字版 | [sources/gaokao.cn-1.pdf](sources/gaokao.cn-1.pdf) | 官方答案键、非选择题参考答案 |
| 21cnjy.com | 2023年新高考山东卷地理高考真题（含解析） | 网页文本 | [sources/21cnjy.com.txt](sources/21cnjy.com.txt) | 题干、题号、分值、答案与解析 |
| renrendoc.com | 2023年山东高考地理真题（解析版） | 网页文本 | [sources/renrendoc.com.txt](sources/renrendoc.com.txt) | 题干、题号、答案与解析核对 |
| gengsan.com | 2023年全省普通高中学业水平等级考试 地理（原卷） | PDF 文字版 | [sources/gengsan.com-1.pdf](sources/gengsan.com-1.pdf) | 卷头、各小问分值 |
| 985ks.com | 2023年山东高考地理试题及答案 | 网页文本 | [sources/985ks.com.txt](sources/985ks.com.txt) | 答案键旁证 |
| qq.com | 【高考真题】2023年高考地理山东卷（附官方答案） | 网页文本（公众号转载） | [sources/qq.com.txt](sources/qq.com.txt) | 小问分值旁证、答案分歧记录 |
| gaokzx.com | 2023年全省普通高中学业水平等级考试 地理 | PDF 扫描版 | [sources/gaokzx.com-1.pdf](sources/gaokzx.com-1.pdf) | 答案键旁证 |
| gaokaozhitongche.com | 2023年全省普通高中学业水平等级考试 地理 | PDF 扫描版 | [sources/gaokaozhitongche.com-1.pdf](sources/gaokaozhitongche.com-1.pdf) | 答案键旁证 |

访问日期：2026-11-29。详见 [sources/SOURCES.md](sources/SOURCES.md)。

## 3. 比对记录

1. **题干/题号/选项**：gengsan.com 原卷 PDF、21cnjy.com、renrendoc.com 第 1—15 题逐题一致；非选择题 16—19 材料、设问一致。
2. **分值**：15×3＝45＋（12＋14＋13＋16）＝100；小问分值 6/6、2/6/6、3/4/6、6/10 取自 gengsan.com 原卷 PDF，与 qq.com 含分值卷头一致。
3. **答案键冲突**：
   - gaokao.cn 官方 PDF ＋ 985ks.com：6 C、7 B、9 D、11 D、13 D；
   - 21cnjy.com 解析版 ＋ renrendoc.com：6 A、7 A、9 A、11 C、13 C；
   - 21cnjy.com 课件 ＋ qq.com 解析：6 A、7 A、9 A、11 C、12 C、13 C、14 D；
   - gaokzx.com ＋ gaokaozhitongche.com 扫描 PDF（搜索引擎文本摘录）：6 A、7 A、9 D、11 D、13 D。
   按多源一致采用 6 A、7 A、9 D、11 D、12 D、13 D、14 A，冲突题 6、7、9、11、12、13、14 均标 `verified: false`；各题 `answer_note` 记录分歧。
4. **评分细则**：检索范围 gaokao.cn、21cnjy.com、renrendoc.com、qq.com、gaokzx.com；仅见参考答案与解析，按规范不作细则；16—19 题各小问全部 `rubric_status: not_found`、`rubric: null`。

## 4. 版权

试题版权归山东省教育招生考试院所有。本目录仅作教学研究性存档，不提供商业下载。
