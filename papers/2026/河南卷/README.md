# 2026 年 河南卷 · 证据与说明

## 1. 试卷信息

| 项目 | 内容 |
| --- | --- |
| 卷头 | 2026 年河南省普通高中学业水平选择性考试（地理），满分 100 分、时间 75 分钟 |
| 结构 | 选择题 16×3＝48；非选择题 17（16 分）、18（16 分）、19（20 分）共 52 分 |
| 数据文件 | [data/2026/河南卷.yaml](../../../data/2026/河南卷.yaml) |
| 验证结论 | 双域名题干、题号、选项、分值逐题一致 → `verified`；综合题答案存在来源分歧，已记录并择取三源一致版本；评分细则全部 `not_found` |

## 2. 来源

| 域名 | 标题 | 形式 | 归档文件 | 用途 |
| --- | --- | --- | --- | --- |
| gaokaozhitongche.com | 2026 年河南省普通高中学业水平选择性考试（地理） | PDF 图片版 8 页（原卷 6 页 + 答案 2 页） | [sources/gaokaozhitongche.com-1.pdf](sources/gaokaozhitongche.com-1.pdf)、[提取文本](sources/gaokaozhitongche.com-1.txt) | 题干、题号、选项、分值；标注“官方答案”的选择题答案 |
| 51jiaoxi.com | 2026 年高考真题——地理（河南卷）试卷（Word 版附答案） | 网页文字版（含答案） | [sources/51jiaoxi.com-1.bin](sources/51jiaoxi.com-1.bin)、[提取文本](sources/51jiaoxi.com-1.txt)、[题目+答案文本](sources/51jiaoxi-questions.txt) | 题干、题号、选项；综合题答案 |
| book118.com | 2026 年河南省高考地理真题卷（含答案与解析）.pdf | 网页预览（文字版） | [sources/book118.com-1.bin](sources/book118.com-1.bin)、[提取文本](sources/book118.com-1.txt) | 卷首信息与第 1 题文字旁证 |
| mp.weixin.qq.com | 高考试卷 \|\| 2026 年高考【河南地理】试题及答案参考 | 微信公众号全文（经 WebSearch 读取） | 未落盘（全文已核对） | 题干与答案旁证 |
| sjds.net | 2026 年高考河南卷地理高考真题 | 网页文字版（答案） | 未落盘（经 WebSearch 核对） | 综合题答案旁证 |

访问日期：2026-11-29。

- gaokaozhitongche.com：<https://img.gaokaozhitongche.com/resource/pdf/paper/202608/20260825012537_W258DE.pdf>
- 51jiaoxi.com：<https://m.51jiaoxi.com/doc-18531085.html>
- book118.com：<https://max.book118.com/html/2026/0629/6050000030012153.shtm>
- mp.weixin.qq.com：<http://mp.weixin.qq.com/s?__biz=MjM5NTYyODkyMg==&mid=2650484637&idx=4&sn=90db745b0f55cb4d785987ebcef06f7f>
- sjds.net：<https://sjds.net/771253.html>

## 3. 比对记录

1. **题干**：gaokaozhitongche.com 原卷图片版与 51jiaoxi.com 文字版的 16 道选择题题干、选项、题号、分值全部一致；17、18、19 题材料、小问及各小问分值（4/6/6、4/6/6、4/6/6/4）一致，结构 48＋52＝100 分一致。
2. **选择题答案**：`1 B、2 A、3 C、4 A、5 D、6 B、7 D、8 D、9 C、10 B、11 A、12 C、13 A、14 B、15 D、16 C`，gaokaozhitongche.com（标注“官方答案”）、51jiaoxi.com、微信三个来源完全一致。
3. **综合题答案冲突（重要）**：gaokaozhitongche.com PDF 第 8 页所载 17/18/19 题答案与 51jiaoxi.com、微信、sjds.net 三个来源不一致。经逐项比对，该版 17 题第(2)(3)项内容分别对应他源第(1)(2)问（“产业转型升级特征”“布局研发中心原因”），疑似答案错位；其 19(1) 含“生长期延长”等与“冻土台地”设问不吻合的内容。故判定该页为错误版本，未采用。数据文件采用 51jiaoxi.com、微信、sjds.net 三个来源一致的答案版本，并在 `verification.discrepancies` 与各题 `answer_note` 中如实记录。
4. **分值**：17 题 4/6/6＝16 分，18 题 4/6/6＝16 分，19 题 4/6/6/4＝20 分，合计 52 分。
5. **评分细则**：检索上述所有来源，未见河南省教育考试院发布的评分细则原文；网络“答案要点”未逐点标分值，按规范全部 `not_found`。

## 4. 页面图

`pages/page-01.png` ～ `page-08.png` 为 gaokaozhitongche.com PDF 第 1—8 页整页影印（100 dpi），对应试卷正文（第 1—6 页）与答案（第 7—8 页）。
`pages/gkztc-1.png` ～ `gkztc-8.png` 为同源逐页影印的副本，便于核对。

## 5. 版权

试题版权归河南省教育考试院所有。本目录仅作教学研究性存档，不提供商业下载；权利人提出异议即删除。

## 评分细则检索记录

- 访问日期：2026-11-30
- 来源：`mp.weixin.qq.com` 微信公众号「海豹智慧」《独家整理｜2026年河南省高考地理官方答案、评分细则与考试数据》，URL 见 `sources/mp.weixin.qq.com-haibao-rubric.txt` 首行。
- 检索方式说明：WebFetch 仅取到引言与题图，正文评分细则为图片；通过 WebSearch 索引快照（OCR 文本）提取 17(1)～19(3) 的逐点分值并归档。
- 逐点核对结论：17(1)(2)(3)、18(1)(2)(3)、19(1)(2)(3) 共 9 小问含“任答N点得M分”或逐点分值，升级 `found`；19(4) 另检索 `cgzdl.com`、`21cnjy.com`、`51jiaoxi.com`、`yeyulingfeng.com` 均只见答案/解析，未取得逐点分值，维持 `not_found`。
